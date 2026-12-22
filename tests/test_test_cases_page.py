from config.settings import BASE_URL
from playwright.sync_api import expect


def test_test_cases_page(page):
    page.goto(BASE_URL)

    page.get_by_role(
        "link", name="Test Cases", exact=True
    ).click()

    expect(page).to_have_url(f"{BASE_URL}/test_cases")
    expect(
        page.get_by_role(
            "heading", name="Test Cases", exact=True
        )
    ).to_be_visible()