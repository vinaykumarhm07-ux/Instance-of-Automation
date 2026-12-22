import os
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

# Headless by default (CI has no screen). Set HEADLESS=0 to watch the browser locally.
HEADLESS = os.getenv("HEADLESS", "1") != "0"


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=HEADLESS)
        yield browser
        browser.close()


REPORT_DIR = Path(__file__).resolve().parent / "reports" / "failures"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Keep each phase's result on the item so the page fixture can see if the test failed.
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture
def page(browser, request):
    context = browser.new_context()
    page = context.new_page()
    yield page
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        # Evidence of what the browser actually saw (useful when CI behaves differently).
        REPORT_DIR.mkdir(parents=True, exist_ok=True)
        name = request.node.name.replace("[", "_").replace("]", "")
        page.screenshot(path=str(REPORT_DIR / f"{name}.png"), full_page=True)
        (REPORT_DIR / f"{name}.txt").write_text(
            f"URL: {page.url}\nTitle: {page.title()}\n", encoding="utf-8"
        )
    context.close()