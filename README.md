# Job Feed

A Python job search API backed by 325 fictional posts in `data/jobs.json`.
Results are returned newest first. A job qualifies for the default fresher
feed if its minimum experience is zero or one year. The feed keeps the first
post for each case-insensitive company, title, and city combination.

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
python -m pytest -q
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
| `/jobs?q=analyst` | Fresher jobs with “analyst” in the title |
| `/jobs?city=Pune&q=analyst` | Fresher analyst jobs in Pune |
| `/jobs?fresher_only=false` | Jobs at all experience levels |

City filters accept aliases such as Bangalore for Bengaluru. City and title
matching ignore case. Zero matches returns HTTP 200 with `[]`.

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
