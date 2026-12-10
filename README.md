# Job Feed

**Selected track** Backend

A Python job search API backed by 325 fictional posts. The API uses FastAPI
and Uvicorn, with pytest and Starlette's test client for verification.

## Feed behavior and fixes

- City aliases now resolve regardless of capitalization.
- Experience ranges use the lowest number. Fresher and internship posts count as zero years, and the default feed accepts zero or one year.
- Duplicate detection compares company, title, and city without regard to case and keeps the first post. URL tracking parameters do not affect the comparison.
- Search combines city and partial-title filters and returns posts newest first.

## Project structure

| Path | Contents |
| --- | --- |
| `data/jobs.json` | Bundled fictional job posts |
| `jobfeed/feed.py` | Feed cleaning and search |
| `jobfeed/api.py` | HTTP routes and dataset loading |
| `tests/` | Original feed tests and search/API tests |
| `ISSUE.md`, `NOTES.md`, `PROMPTS.md` | Assignment, implementation notes, and AI disclosure |
| `requirements.txt`, `.gitignore` | Pinned dependencies and local artifact exclusions |

## Run locally

Use Python 3.11 or later. From the project root, create and activate a virtual
environment in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS, use these commands.

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies, run the tests, and start the server.

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m uvicorn jobfeed.api:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to try the API. The
`/health` endpoint returns `{"status":"ok"}`.

## API examples

Send these GET requests to `http://127.0.0.1:8000`.

| Request | Result |
| --- | --- |
| `/jobs` | Fresher jobs |
| `/jobs?city=Pune` | Fresher jobs in Pune |
| `/jobs?q=analyst` | Fresher jobs with `analyst` in the title |
| `/jobs?city=Pune&q=analyst` | Fresher analyst jobs in Pune |
| `/jobs?fresher_only=true` | Same fresher filter as the default |
| `/jobs?fresher_only=false` | Jobs at all experience levels |

City filters accept aliases such as Bangalore for Bengaluru. City and title
matching ignore case. A search with zero matches returns HTTP 200 with `[]`.
An invalid `fresher_only` value returns HTTP 422.

## Deploy to Render

Push the project to a GitHub repository, then create a Python Web Service in
Render and connect that repository. Use the repository root and these settings.

| Setting | Value |
| --- | --- |
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn jobfeed.api:app --host 0.0.0.0 --port $PORT` |
| Health check path | `/health` |

After Render finishes deploying, check `/health`, `/docs`, and
`/jobs?city=Pune&q=analyst` on the service URL.
[Render's FastAPI deployment guide](https://render.com/docs/deploy-fastapi)

## Known limitations

The API reads the bundled JSON when it starts. Restart the server after
changing the dataset. Duplicate detection keeps the first record in dataset
order, even when a later copy has a newer date.
