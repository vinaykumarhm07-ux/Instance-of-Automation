import pytest


@pytest.mark.xfail(reason="External website returned queue-full response")
def test_website_availability(page):
    page.goto("https://www.automationexercise.com/", timeout=30000)
    assert page.title() != ""