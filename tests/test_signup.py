from pages.signup_login_page import SignupLoginPage
from config.settings import TEST_EMAIL


def test_signup_form_is_displayed(page):
    signup_page = SignupLoginPage(page)
    signup_page.open()

    assert signup_page.verify_page_loaded()
    assert signup_page.signup_name.is_visible()
    assert signup_page.signup_email.is_visible()
    assert signup_page.signup_button.is_visible()


def test_register_existing_email(page):
    signup_page = SignupLoginPage(page)
    signup_page.open()

    signup_page.start_signup(
        name="QA Test User",
        email=TEST_EMAIL
    )

    assert signup_page.verify_duplicate_email()