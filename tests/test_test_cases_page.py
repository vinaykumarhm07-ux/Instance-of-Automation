import pytest

from config.settings import BASE_URL
from pages.overlays import dismiss_overlays
from playwright.sync_api import expect


# An ad overlay on the live site can swallow the click; retry the whole test.
@pytest.mark.flaky(reruns=2, reruns_delay=3)
def test_test_cases_page(page):
    page.goto(BASE_URL)
    dismiss_overlays(page)

    page.get_by_role(
        "link", name="Test Cases", exact=True
    ).click()

    expect(page).to_have_url(f"{BASE_URL}/test_cases")
    expect(
        page.get_by_role(
            "heading", name="Test Cases", exact=True
        )
    ).to_be_visible()