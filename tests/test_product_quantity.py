from config.settings import TEST_EMAIL, TEST_PASSWORD
from pages.signup_login_page import SignupLoginPage
from pages.shop_page import ShopPage
from playwright.sync_api import expect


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