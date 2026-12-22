import pytest

from config.settings import TEST_EMAIL, TEST_PASSWORD
from pages.signup_login_page import SignupLoginPage
from pages.shop_page import ShopPage
from playwright.sync_api import expect


# The live site sometimes returns a "queue full" page under load; retry the whole test.
@pytest.mark.flaky(reruns=2, reruns_delay=3)
def test_product_quantity_in_cart(page):
    login = SignupLoginPage(page)
    shop = ShopPage(page)

    login.open()
    login.login(TEST_EMAIL, TEST_PASSWORD)
    assert login.verify_login_success()

    shop.clear_cart()
    shop.open_products()
    shop.add_product("Blue Top")
    shop.open_cart()

    expect(shop.cart_rows()).to_have_count(1)
    shop.verify_product_quantity("Blue Top", 1)