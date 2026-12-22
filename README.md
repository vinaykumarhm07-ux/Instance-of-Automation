# QA Automation Framework

A web UI test automation framework built with Python, Pytest, and Playwright, using the Page Object Model (POM).

## Application Under Test

[Automation Exercise](https://www.automationexercise.com/)

## Technology Stack

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Pytest | Test runner and fixtures |
| Playwright | Browser automation |
| pytest-html | HTML test reports |
| python-dotenv | Environment variable loading |

## Project Structure

```text
automation_framework/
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
├── .env                 # Local only; do not commit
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
.venv\\Scripts\\Activate.ps1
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

Run the complete suite:

```powershell
python -m pytest -v -s
```

Run a specific test module:

```powershell
python -m pytest tests/test_login.py -v -s
```

Run the end-to-end shopping journey:

```powershell
python -m pytest tests/test_shopping_journey.py -v -s
```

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

Generate or refresh it by running:

```powershell
python -m pytest -v -s
```

## Latest Recorded Test Run

Recorded result on December 21, 2026:

| Result | Count |
|---|---:|
| Passed | 8 |
| Failed | 0 |
| XPASS | 1 |
| Total | 9 |

The XPASS belongs to the external website availability test. It is retained in the report for visibility. This is a historical result, not a guarantee that a future run will produce the same outcome.

## Design Practices

- Page Object Model separates page interactions from test assertions.
- Pytest fixtures manage browser and page lifecycle.
- Credentials are loaded from environment variables.
- Test modules cover independently executable functional scenarios.
- pytest-html provides a browsable execution report.

## Current Scope and Future Work

Current scope covers the functional scenarios listed above. Potential future improvements include failure screenshots, structured logging, test-data isolation, cross-browser execution, and continuous integration.

These improvements should be implemented and verified before being described as completed capabilities.
