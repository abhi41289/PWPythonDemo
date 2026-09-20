# Repository Guidelines

## Project Structure & Module Organization

This repository contains a Python Playwright Page Object Model (POM) for an e-commerce UI. Keep browser-facing page objects in `pages/`; each `*_page.py` file owns locators and reusable interactions for one screen or flow. Shared support code belongs in `utilities/`: `data_reader_util.py` loads JSON, CSV, and Excel fixtures, while `random_data_util.py` generates test data. Store fixture inputs in `testdata/`, and keep stable credentials and expected values in `config.py`. Add automated tests in a top-level `tests/` directory, grouped by feature (for example, `tests/test_login.py`).

## Setup, Test, and Development Commands

No dependency manifest or committed test suite is currently included. Create and activate a virtual environment, then install the libraries used by the source:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install
pytest -q
ruff check config.py pages utilities tests
```

The Playwright install command downloads browser binaries. `pytest -q` runs the suite; use `pytest -q tests/test_login.py` to focus on a feature. `ruff check config.py pages utilities tests` checks maintained application code for imports and common Python errors. Do not commit `.venv/`, browser downloads, screenshots, or trace output.

GitHub Actions runs linting and unit tests on pushes and pull requests to `main` or `master`. Run a deployed browser smoke check locally with `BASE_URL=https://example.test pytest -m e2e`; the **Delivery Verification** workflow runs the same check on a manually selected staging or production URL.

## Coding Style & Naming Conventions

Use Python with four-space indentation, `snake_case` for modules, methods, variables, and locator attributes, and `PascalCase` for page-object classes. Name page-object modules `*_page.py` and tests `test_*.py`. Type public method parameters and returns when practical, as existing Playwright `Page` annotations demonstrate. Keep locators in `__init__`; expose small action or query methods such as `click_login()` and `get_login_error()` rather than reaching into locators from tests. Prefer robust CSS or text locators and Playwright `expect` assertions over sleeps and fragile XPath.

## Testing Guidelines

Write pytest tests around user-visible outcomes: successful and invalid login, search, cart, checkout, and registration. Instantiate page objects in tests and keep test data in `testdata/` rather than hard-coding credentials. Name tests descriptively, for example `test_login_rejects_invalid_credentials`. Cover both success and validation/error paths for each modified flow. Run the relevant test file before opening a pull request; run `pytest -q` for cross-page changes.

## Commit & Pull Request Guidelines

This checkout has no Git history, so no repository-specific convention can be inferred. Use short imperative commit subjects such as `Add checkout confirmation assertion`. Keep commits focused. Pull requests should summarize behavior changes, list commands run, link the related issue when applicable, and include screenshots or Playwright traces for UI-visible changes. Call out fixture or configuration changes explicitly and never commit real credentials.
