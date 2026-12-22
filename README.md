# QA Automation Framework

A web UI test automation framework built with Python, Pytest, and Playwright, using the Page Object Model (POM). It runs in GitHub Actions on every push and pull request to `main`.

## Application Under Test

[Automation Exercise](https://www.automationexercise.com/)

This is a public demo site that the tests use over the internet. Test results depend on that site being available (see *Known Limitation* below).

## Technology Stack

| Tool | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Pytest 9.2.0 | Test runner and fixtures |
| Playwright 1.66.1 | Browser automation |
| pytest-html | HTML test reports |
| python-dotenv | Environment variable loading |
| GitHub Actions | Continuous integration |

## Project Structure

```text
automation_framework/
├── .github/
│   └── workflows/
│       └── ui-tests.yml
├── config/
│   └── settings.py
├── pages/
│   ├── __init__.py
│   ├── signup_login_page.py
│   └── shop_page.py
├── tests/
│   ├── test_homepage.py
│   ├── test_login.py
│   ├── test_product_quantity.py
│   ├── test_shopping_journey.py
│   ├── test_signup.py
│   ├── test_site_availability.py
│   └── test_test_cases_page.py
├── reports/
├── .env                 # Local only; never committed
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
```

### 3. Configure credentials

Create a `.env` file in the project root:

```env
TEST_EMAIL=your_test_email
TEST_PASSWORD=your_test_password
```

Keep `.env` out of version control. Do not place real credentials in source files or documentation.

## Running Tests

The browser runs **headless** (no visible window) by default. This is what CI uses.

Run the complete suite:

```powershell
python -m pytest -v -s
```

To watch the browser locally, set `HEADLESS` to `0` for the current PowerShell session:

```powershell
$env:HEADLESS = "0"
python -m pytest tests/test_login.py -v -s
Remove-Item Env:HEADLESS
```

Run a specific test module:

```powershell
python -m pytest tests/test_login.py -v -s
```

Run the end-to-end shopping journey:

```powershell
python -m pytest tests/test_shopping_journey.py -v -s
```

## Continuous Integration

The workflow `.github/workflows/ui-tests.yml` runs on every push to `main`, on every pull request, and on demand from the Actions tab. It installs dependencies, runs the suite headless, and uploads the HTML report as an artifact (`ui-test-report`), even when tests fail.

The workflow reads the credentials from repository secrets. To enable it, add two secrets in the repository:

1. Open the repository on GitHub and go to **Settings → Secrets and variables → Actions**.
2. Select **New repository secret** and add `TEST_EMAIL` with the test account email.
3. Add `TEST_PASSWORD` with the test account password.

Without these secrets, `config/settings.py` stops the run with "Login credentials missing from .env".

## Test Coverage

| Test module | Scenario coverage |
|---|---|
| `test_homepage.py` | Homepage load |
| `test_login.py` | Valid and invalid login |
| `test_product_quantity.py` | Product quantity in cart |
| `test_shopping_journey.py` | Login, product selection, cart checks, checkout, payment, order confirmation, and logout |
| `test_signup.py` | Signup form and duplicate-email behavior |
| `test_site_availability.py` | External website availability |
| `test_test_cases_page.py` | Test Cases page navigation |

## HTML Reporting

The configured pytest-html report is generated at:

```text
reports/report.html
```

It is regenerated on every run. In CI it is available as the `ui-test-report` artifact on the workflow run page.

## Verified Test Runs

Both runs were headless, on Windows 11, Python 3.13, on December 22, 2026.

| Run | Passed | Failed | XPASS | Total | Notes |
|---|---:|---:|---:|---:|---|
| 1 | 7 | 1 | 1 | 9 | `test_product_quantity_in_cart` failed. The site returned a Cloudflare 520 error page during that run. |
| 2 | 8 | 0 | 1 | 9 | Same code, rerun. The site returned HTTP 200. |

The XPASS belongs to the external website availability test. It is kept in the report for visibility.

These are two local runs, not a guarantee. A run can fail when the external site is down, as run 1 did.

### CI

The GitHub Actions run [#15](https://github.com/vinaykumarhm07-ux/Instance-of-Automation/actions/runs/51109466906) on commit `2f07cab` passed (success, December 22, 2026). Earlier CI runs failed because the live site returned blank, "queue full" or ad-overlay pages to GitHub's runners. Failed runs should be checked against the uploaded `ui-test-report` artifact (see `reports/failures/`) before debugging the code.

## Known Limitation

Every test loads pages from `automationexercise.com` over the internet. If that site is slow or down, tests fail even though the framework is working. Check the report for the error page before debugging the framework.

## Design Practices

- Page Object Model separates page interactions from test assertions.
- Pytest fixtures manage browser and page lifecycle.
- Credentials are loaded from environment variables, and from repository secrets in CI.
- Browser runs headless by default for CI; `HEADLESS=0` shows it locally.
- Test modules cover independently executable functional scenarios.
- pytest-html provides a browsable execution report, uploaded as a CI artifact.

## Current Scope and Future Work

Current scope covers the functional scenarios listed above, run headless in CI. Potential future improvements include failure screenshots, structured logging, test-data isolation, and cross-browser execution.

These improvements should be implemented and verified before being described as completed capabilities.
