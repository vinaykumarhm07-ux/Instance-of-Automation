import pytest

from config.settings import TEST_EMAIL, TEST_PASSWORD
from pages.signup_login_page import SignupLoginPage


@pytest.mark.auth
def test_valid_login(page):
    login_page = SignupLoginPage(page)
    login_page.open()
    login_page.login(TEST_EMAIL, TEST_PASSWORD)

    assert login_page.verify_login_success()


@pytest.mark.auth
def test_invalid_login(page):
    login_page = SignupLoginPage(page)
    login_page.open()
    login_page.login(TEST_EMAIL, "WrongPassword123!")

    assert login_page.verify_invalid_login()