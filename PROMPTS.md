Act as a senior Python backend engineer helping me complete a hiring assessment in the currently opened repository, `job-feed-starter`.

## Project context

This is a small Python job feed containing 325 fictional job posts in `data/jobs.json`. The existing `jobfeed/feed.py` cleans the data into a fresher-only job feed.

The hiring assessment has an expected completion time of 60–90 minutes. Keep the implementation simple, readable, maintainable and suitable for a junior developer to explain and modify during a live interview.

I have selected the Backend track.

## Phase 1: Inspect the repository

Before modifying anything:

- Read README.md, ISSUE.md, jobfeed/feed.py, tests/test_feed.py and the existing repository structure.
- Inspect the structure and fields of data/jobs.json.
- Check the current Git status and preserve my existing changes.
- Understand all requirements from ISSUE.md.
- Run the existing tests using `python -m pytest -q`.
- Identify the root cause of any remaining failures.
- Do not assume that previously failing tests are still failing, because I may have already fixed some bugs manually.

## Phase 2: Fix and verify existing bugs

The original three failing tests were:

1. `test_city_aliases_ignore_case`
2. `test_min_years_takes_the_lowest_number`
3. `test_dedupe_ignores_case_and_tracking_params`

Requirements:

- City normalization must handle case-insensitive aliases.
- Experience parsing must return the smallest numeric experience requirement rather than the last number.
- Duplicate detection must handle case differences and follow the duplicate identity rules specified in ISSUE.md.
- Handle URL tracking parameters according to the actual repository requirements. Do not unnecessarily change the duplicate identity logic.
- Preserve all existing function names and public interfaces.
- Do not modify, delete, skip or weaken any existing tests.
- Do not hardcode values just to pass the visible tests.
- Consider reasonable edge cases because the hiring team will run hidden tests.
- Preserve existing intended behaviour.

Run the original tests again and verify that all three pass.

## Phase 3: Implement backend search

Add the following exact function signature to `jobfeed/feed.py`:

```python
def search(jobs, city=None, role_contains=None, fresher_only=True):
```

Requirements:

- Accept a list of job posts.
- Support optional city filtering.
- Support case-insensitive partial matching of job titles using `role_contains`.
- Support case-insensitive city matching and existing city aliases.
- When `fresher_only=True`, return only jobs that satisfy the existing fresher eligibility rules.
- When `fresher_only=False`, allow non-fresher jobs as well.
- Support combined filters.
- Handle empty results gracefully.
- Reuse existing helper functions wherever appropriate.
- Avoid mutating the original input data.
- Follow ISSUE.md and existing repository conventions whenever they provide more specific requirements.

Keep the search logic independent of the web framework so it can be tested directly.

## Phase 4: Build the REST API

Use FastAPI with Uvicorn.

Create a small API module in a suitable location within the existing repository structure.

Implement:

```http
GET /jobs
GET /jobs?city=Pune
GET /jobs?q=analyst
GET /jobs?city=Pune&q=analyst
GET /jobs?fresher_only=false
```

Requirements:

- Load the existing data/jobs.json dataset.
- Map the `q` query parameter to `role_contains`.
- Default `fresher_only` to True.
- Reuse the search function instead of duplicating business logic in the API.
- Return matching jobs as JSON.
- Return an empty list with HTTP 200 when no jobs match.
- Use reliable file paths so the application does not depend unnecessarily on the current working directory.
- Use FastAPI's built-in Swagger documentation.
- Optionally add a simple `/health` endpoint for deployment verification.
- Ensure the application can run locally on Windows and on a Linux hosting platform.

Do not introduce a database, authentication, Redis, Docker, microservices, frontend application or unnecessary architectural layers.

## Phase 5: Testing

Keep all original tests unchanged.

Create a separate test file for the new functionality.

Cover at least:

- Default fresher-only search.
- Case-insensitive city filtering.
- City alias filtering.
- Case-insensitive partial title matching.
- Combined city and title filters.
- Search with fresher_only=False.
- No matching results.
- Empty input.
- Input data remaining unchanged.
- API endpoint behaviour and query parameters.

Run the complete test suite using:

```bash
python -m pytest -q
```

Fix any implementation failures and report the actual final test results.

Do not claim that tests passed unless they were executed successfully.

## Phase 6: Documentation and deployment readiness

Create or update the following files as necessary:

- `requirements.txt` containing the required dependencies.
- `.gitignore` excluding virtual environments, Python caches, local secrets and other generated files.
- `README.md` containing installation instructions, test commands, local server startup commands, API examples and deployment instructions.
- `NOTES.md` with a maximum of 10 lines.

NOTES.md must honestly describe:

- What originally broke.
- What was changed.
- What was deliberately discarded or avoided.
- Any remaining limitations.

Do not invent discarded implementations or limitations.

Create `PROMPTS.md` containing this actual AI prompt and any additional prompts that are available in the conversation. Do not fabricate prompts or claim that the entire AI usage history has been captured.

Make the project ready for deployment on a suitable Python hosting platform such as Render. Provide the correct build and start commands.

Do not claim deployment is successful unless a live endpoint has actually been verified.

## Phase 7: Final audit

Before finishing:

- Run the entire test suite.
- Verify the API starts successfully.
- Test the actual API with representative requests.
- Review Git diff and Git status.
- Confirm that existing tests were not modified.
- Confirm that all original function names remain unchanged.
- Confirm that NOTES.md contains no more than 10 lines.
- Check that no credentials, virtual environments or unnecessary generated files will be committed.
- Remove only unnecessary files generated during your own work.

Do not push to GitHub, create external accounts or perform external deployment without my approval.

## Coding guidelines

- Use straightforward, idiomatic Python.
- Follow PEP 8.
- Use descriptive variable names.
- Add useful type hints where appropriate.
- Use short docstrings for important functions.
- Keep comments meaningful.
- Preserve the existing project structure wherever possible.
- Avoid unnecessary abstractions and dependencies.
- Prefer Python standard-library functionality wherever practical.
- Do not rewrite the entire project when small changes are sufficient.

## Final response

After completing the implementation, provide:

1. Summary of the original bugs and their root causes.
2. Explanation of each fix.
3. List of created and modified files.
4. Explanation of how search and the API work.
5. Actual test results.
6. Commands to run the application locally.
7. Example API requests.
8. GitHub publishing instructions.
9. Deployment instructions.
10. Any incomplete requirements or limitations.
11. A short explanation of the important code that I should understand for the live interview.

Work directly on the repository files. Do not just provide code snippets or a theoretical implementation plan. Inspect, implement, test and verify the work.