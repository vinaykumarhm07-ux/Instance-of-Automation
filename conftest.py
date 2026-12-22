import os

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


@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()