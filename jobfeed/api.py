"""HTTP endpoints for the bundled job feed."""

from pathlib import Path

from fastapi import FastAPI

from jobfeed.feed import load, search

app = FastAPI(title="Job Feed")
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "jobs.json"
JOBS = load(DATA_PATH)


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True,
) -> list[dict[str, str]]:
    """Return jobs that match the supplied filters."""
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)


@app.get("/health")
def health() -> dict[str, str]:
    """Report that the service is running."""
    return {"status": "ok"}
