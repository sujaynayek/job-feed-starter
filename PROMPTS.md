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

---

## Final code review and submission audit prompt

Act as a senior Python backend engineer performing the final code review and submission-readiness audit of my `job-feed-starter` hiring assessment.

The core Backend track implementation is complete. All 13 manual API verification scenarios have passed. Do not rebuild the project or introduce unnecessary features.

Your objective is to polish the existing code, file structure, documentation and testing according to the original hiring requirements.

## 1. Review the original requirements

Read ISSUE.md, README.md and the complete repository before making changes.

The mandatory requirements are:

- Fix the three original bugs without modifying the original tests.
- Preserve all original function names and signatures.
- Implement `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py`.
- Expose `GET /jobs?city=Pune&q=analyst`.
- Return JSON sorted newest first.
- Write NOTES.md with a maximum of 10 lines.
- Prepare the project for a public GitHub repository.
- Make the backend deployment-ready.
- Disclose actual AI prompts used during development.

We selected the Backend track. Do not implement the Frontend track.

## 2. Code quality and polishing

Review all Python source files and improve them only where necessary.

- Follow PEP 8 conventions.
- Maintain consistent indentation, spacing and blank lines.
- Organise imports correctly.
- Use clear and descriptive variable names.
- Add concise, useful docstrings where appropriate.
- Remove unused imports, variables, redundant comments and dead code.
- Use appropriate type hints without overcomplicating the implementation.
- Keep business logic separate from HTTP endpoint logic.
- Preserve existing behaviour and backward compatibility.
- Do not rename existing public functions.
- Do not change the original tests.
- Avoid unnecessary abstractions, classes, services or design patterns.

The code should look like a practical, well-written junior developer's submission that I can understand and modify during a live interview.

## 3. Verify business logic

Review the following functions carefully:

- load()
- normalize_city()
- min_years()
- is_fresher()
- dedupe()
- fresher_feed()
- search()

Verify:

- Case-insensitive city aliases.
- Correct minimum experience extraction.
- Correct handling of fresher and internship posts.
- Case-insensitive duplicate detection.
- Preservation of the intended duplicate identity rules.
- Case-insensitive partial title searching.
- Combined city and role filtering.
- Default fresher-only behaviour.
- `fresher_only=False` returns all experience levels, not exclusively experienced jobs.
- Empty search results.
- Newest-first sorting using the actual dataset's date format.
- No unintended mutation of input data.

Do not introduce speculative changes just to anticipate hidden tests. Make changes only when supported by the requirements or a demonstrated bug.

## 4. Review the API

Review `jobfeed/api.py`.

Ensure the following endpoints work correctly:

- GET /jobs
- GET /jobs?city=Pune
- GET /jobs?q=analyst
- GET /jobs?city=Pune&q=analyst
- GET /jobs?fresher_only=true
- GET /jobs?fresher_only=false
- GET /health
- GET /docs

Ensure that:

- Query parameters are handled correctly.
- Invalid boolean parameters return appropriate validation errors.
- No matching jobs returns HTTP 200 with an empty JSON array.
- The dataset path works independently of the current working directory.
- The API is suitable for deployment on Render.
- Business logic is not duplicated inside API endpoints.

Do not add unnecessary endpoints, authentication, databases, caching, Docker or frontend functionality.

## 5. Clean the repository structure

Review the complete file and folder structure.

Keep it minimal and appropriate for a small Python backend assignment.

- Preserve the original dataset and mandatory repository files.
- Preserve all original tests.
- Remove only confirmed unnecessary temporary files or generated development artifacts.
- Do not delete my virtual environment or unrelated personal files.
- Ensure `.venv`, `__pycache__`, `.pytest_cache`, `.env` and other local artifacts are excluded through `.gitignore`.
- Ensure there are no credentials, secrets, unnecessary dependencies or machine-specific paths.
- Avoid creating additional directories unless genuinely required.

## 6. Polish README.md

Make README.md concise, professional and easy for a reviewer to follow.

Include:

- Project overview.
- Selected track: Backend.
- Original bugs and implemented fixes.
- Features.
- Technology stack.
- Project structure.
- Python version requirements.
- Virtual environment setup for Windows and Linux/macOS.
- Dependency installation.
- Commands to run tests.
- Commands to start the server.
- API endpoint examples.
- Swagger documentation URL.
- Deployment instructions for Render.
- Known limitations.

Use commands that actually match the repository.

Do not include fabricated deployment URLs, performance claims, test results or features.

## 7. Review NOTES.md

Ensure NOTES.md contains no more than 10 physical lines.

It must honestly explain:

- What broke.
- What was changed.
- What was deliberately discarded or avoided.
- Any relevant limitations.

Keep it natural, concise and factual. Preserve the distinction between fixes I made manually and changes made with AI assistance.

## 8. Review PROMPTS.md

The hiring team explicitly allows AI assistance but requires disclosure of prompts.

- Preserve all previously recorded actual prompts.
- Append this final polishing prompt.
- Include any additional prompts available in the current conversation.
- Do not fabricate missing prompts.
- Do not remove evidence of AI assistance.
- Clearly identify any earlier prompts that still need to be added manually.

## 9. Review dependencies

Verify requirements.txt contains all dependencies required to run the application and execute its tests.

Check compatibility with the current Python environment and the intended deployment environment.

Avoid unnecessary packages. Use compatible dependency versions and ensure a fresh installation works.

Do not introduce a new dependency manager.

## 10. Final verification

Run:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

Verify:

- All three original tests pass.
- All additional tests pass.
- Original test files remain unchanged.
- Original public function names and signatures remain unchanged.
- The API starts successfully.
- All required API behaviours work.
- NOTES.md contains no more than 10 lines.
- Documentation commands are accurate.
- No sensitive or generated files will be committed.

If Git metadata exists, review Git status and Git diff. Otherwise, report that Git-based comparison is unavailable.

Do not claim successful verification unless you actually performed it.

## 11. Final report

After completing the audit and necessary improvements, provide:

1. Final repository structure.
2. List of modified files.
3. Explanation of each improvement.
4. Actual test results.
5. API verification results.
6. Original hiring requirements compliance checklist.
7. Remaining limitations.
8. Exact GitHub publishing commands.
9. Exact Render deployment configuration.
10. Final submission-readiness status.

Do not push to GitHub or deploy externally without my approval.

Important: This is a small hiring assignment, not an enterprise production system. Prioritise correctness, simplicity, readability and honest documentation. If something already works correctly, leave it unchanged.

Work directly on the repository files and complete the final audit.

---

These are the two substantive prompts available in this conversation. No specific missing prompt was identified. Any earlier prompts used elsewhere must be added manually.
