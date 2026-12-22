def test_homepage_loads(page):
    page.goto("https://www.automationexercise.com/")
    assert page.title() != ""