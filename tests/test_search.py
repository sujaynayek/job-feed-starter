from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

from jobfeed import api
from jobfeed.feed import is_fresher, search


@pytest.fixture
def jobs():
    return [
        {
            "id": job_id,
            "title": title,
            "city": city,
            "experience": experience,
            "posted_on": posted_on,
            "company": "Example Co",
        }
        for job_id, title, city, experience, posted_on in [
            ("1", "Data Analyst", "pune", "0-2 yrs", "2026-11-20"),
            ("2", "Business Analyst", "BaNgAlOrE", "1-3 years", "2026-11-22"),
            ("3", "Senior Data Analyst", "Pune", "5+ years", "2026-11-23"),
            ("4", "Developer", "PUNE", "Internship", "2026-11-21"),
        ]
    ]


@pytest.mark.parametrize(
    ("filters", "expected_ids"),
    [
        ({}, ["2", "4", "1"]),
        ({"city": "pUnE"}, ["4", "1"]),
        ({"city": " BANGALORE "}, ["2"]),
        ({"city": "bengaluru"}, ["2"]),
        ({"role_contains": "aNaLy"}, ["2", "1"]),
        ({"city": "Pune", "role_contains": "analyst"}, ["1"]),
        ({"fresher_only": False}, ["3", "2", "4", "1"]),
        ({"city": "Unknown"}, []),
    ],
)
def test_search_filters_and_order(jobs, filters, expected_ids):
    assert [job["id"] for job in search(jobs, **filters)] == expected_ids


def test_search_empty_input():
    assert search([]) == []


def test_search_leaves_input_unchanged(jobs):
    original = deepcopy(jobs)
    matches = search(jobs, fresher_only=False)
    assert matches[1]["city"] == "Bengaluru"
    matches[1]["city"] = "Changed"
    assert jobs == original


@pytest.mark.parametrize(
    ("query", "expected_ids"),
    [
        ("", ["2", "4", "1"]),
        ("?city=pUnE", ["4", "1"]),
        ("?q=ANALYST", ["2", "1"]),
        ("?city=Pune&q=analyst", ["1"]),
        ("?fresher_only=false", ["3", "2", "4", "1"]),
        ("?city=Pune&q=analyst&fresher_only=false", ["3", "1"]),
        ("?city=unknown", []),
    ],
)
def test_jobs_endpoint(jobs, monkeypatch, query, expected_ids):
    monkeypatch.setattr(api, "JOBS", jobs)
    response = TestClient(api.app).get(f"/jobs{query}")
    assert response.status_code == 200
    assert [job["id"] for job in response.json()] == expected_ids


def test_api_uses_bundled_data():
    client = TestClient(api.app)
    jobs = client.get("/jobs").json()
    assert jobs and all(is_fresher(job) for job in jobs)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/docs").status_code == 200
