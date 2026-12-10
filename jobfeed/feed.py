"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    """Read job posts from a JSON file."""
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def normalize_city(city):
    """Use the canonical spelling for known city aliases."""
    city = city.strip()
    return CITY_ALIASES.get(city.casefold(), city.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    experience = experience.lower()
    if "fresher" in experience or "intern" in experience:
        return 0
    numbers = re.findall(r"\d+", experience)
    return min(map(int, numbers), default=None)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    years = min_years(job["experience"])
    return years is not None and years <= 1


def dedupe(jobs):
    """Keep the first post per company, title, and city, ignoring case."""
    seen = set()
    unique_jobs = []
    for job in jobs:
        key = (
            job["company"].lower(),
            job["title"].lower(),
            job["city"].lower(),
        )
        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)
    return unique_jobs


def fresher_feed(jobs):
    """Return deduplicated fresher posts with normalized cities."""
    return [
        dict(job, city=normalize_city(job["city"]))
        for job in dedupe(jobs)
        if is_fresher(job)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Return matching cleaned posts ordered by newest posting date first."""
    feed = (
        fresher_feed(jobs)
        if fresher_only
        else [
            dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)
        ]
    )
    target_city = normalize_city(city).casefold() if city is not None else None
    title_query = role_contains.casefold() if role_contains is not None else ""
    matches = [
        job
        for job in feed
        if (target_city is None or job["city"].casefold() == target_city)
        and title_query in job["title"].casefold()
    ]
    return sorted(
        matches, key=lambda job: job.get("posted_on") or "", reverse=True
    )
