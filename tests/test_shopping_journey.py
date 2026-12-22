
import pytest

from config.settings import TEST_EMAIL, TEST_PASSWORD
from pages.signup_login_page import SignupLoginPage
from pages.shop_page import ShopPage
from playwright.sync_api import expect


# The live site is slow or intermittent from CI runners; retry the whole journey,
# not individual steps, so each attempt starts from a fresh browser context.
@pytest.mark.flaky(reruns=2, reruns_delay=3)
def test_login_shopping_cart_checkout_logout(page):

    login = SignupLoginPage(page)
    shop = ShopPage(page)

    # STEP 1: Login
    login.open()
    login.login(TEST_EMAIL, TEST_PASSWORD)

    assert login.verify_login_success(), "Login failed"

    # STEP 2: Clear products from previous test runs
    shop.clear_cart()

    # STEP 3: Browse products
    shop.open_products()

    # STEP 4: Add four products
    products = [
        "Blue Top",
        "Men Tshirt",
        "Sleeveless Dress",
        "Winter Top"
    ]

    for product in products:
        shop.add_product(product)

    # STEP 5: Open cart
    shop.open_cart()

    # STEP 6: Verify four products
    expect(shop.cart_rows()).to_have_count(4)

    for product in products:
        assert shop.verify_product_in_cart(
            product
        ), f"{product} was not found in cart"

    # STEP 7: Remove Blue Top
    shop.remove_product("Blue Top")

    # STEP 8: Verify three products remain
    expect(shop.cart_rows()).to_have_count(3)

    assert not shop.verify_product_in_cart("Blue Top")

    for product in products[1:]:
        assert shop.verify_product_in_cart(
            product
        ), f"{product} is missing after removal"

    # STEP 9: Proceed to checkout
    shop.checkout()

    # STEP 10: Place order
    shop.place_order()

    # STEP 11: Make payment
    shop.make_payment()

    # STEP 12: Verify order confirmation
    expect(
        page.get_by_role(
            "heading",
            name="Order Placed!",
            exact=True
        )
    ).to_be_visible()

    # STEP 13: Click Continue
    shop.continue_after_order()

    # STEP 14: Logout
    login.logout()

    expect(page).to_have_url(
    "https://www.automationexercise.com/login",
    timeout=15000
    )