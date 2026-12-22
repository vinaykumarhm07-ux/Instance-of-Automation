
import re

from config.settings import BASE_URL
from pages.overlays import dismiss_overlays
from playwright.sync_api import expect


class ShopPage:

    def __init__(self, page):
        self.page = page

    # Open product listing
    def open_products(self):
        self.page.goto(f"{BASE_URL}/products")
        expect(
            self.page.get_by_text("All Products", exact=True)
        ).to_be_visible(timeout=15000)

    # Add product using hover overlay
    def add_product(self, product_name):
        product = self.page.locator(
            ".product-image-wrapper"
        ).filter(has_text=product_name).first

        expect(product).to_be_visible(timeout=10000)
        product.scroll_into_view_if_needed()
        product.hover()

        add_button = product.locator(
            ".product-overlay a.add-to-cart"
        )

        add_button.wait_for(state="visible", timeout=10000)
        add_button.click()

        modal = self.page.locator("#cartModal")
        modal.wait_for(state="visible", timeout=10000)

        continue_button = modal.get_by_role(
            "button", name="Continue Shopping"
        )

        continue_button.click()
        modal.wait_for(state="hidden", timeout=10000)

    # Open shopping cart
    def open_cart(self):
        self.page.get_by_role(
            "link", name="Cart"
        ).click()

        expect(
            self.page.get_by_text("Shopping Cart")
        ).to_be_visible(timeout=10000)

    # Cart rows
    def cart_rows(self):
        return self.page.locator(
            "#cart_info_table tbody tr"
        )

    # Clear previous cart items
    def clear_cart(self):
        self.open_cart()
        rows = self.cart_rows()

        while rows.count() > 0:
            initial_count = rows.count()

            rows.first.locator(
                ".cart_quantity_delete"
            ).click()

            expect(rows).to_have_count(
                initial_count - 1,
                timeout=15000
            )

    # Verify product exists in cart
    def verify_product_in_cart(self, product_name):
        return self.cart_rows().filter(
            has_text=product_name
        ).count() > 0

    # Remove selected product
    def remove_product(self, product_name):
        row = self.cart_rows().filter(
            has_text=product_name
        )

        expect(row).to_have_count(1, timeout=10000)

        initial_count = self.cart_rows().count()

        row.locator(".cart_quantity_delete").click()

        expect(self.cart_rows()).to_have_count(
            initial_count - 1,
            timeout=15000
        )

    # Proceed to checkout
    def checkout(self):
        checkout_button = self.page.get_by_text(
            "Proceed To Checkout", exact=True
        )

        checkout_button.scroll_into_view_if_needed()
        checkout_button.click()

        expect(
            self.page.get_by_text(
                "Address Details", exact=True
            )
        ).to_be_visible(timeout=15000)

    # Place order
    def place_order(self):
        place_order_button = self.page.get_by_role(
            "link", name="Place Order"
        )

        place_order_button.scroll_into_view_if_needed()
        place_order_button.click()

        expect(
            self.page.get_by_role(
                "heading", name="Payment"
            )
        ).to_be_visible(timeout=15000)

    # Enter payment details
    def make_payment(self):
        self.page.locator(
            "[data-qa='name-on-card']"
        ).fill("QA Test User")

        self.page.locator(
            "[data-qa='card-number']"
        ).fill("4111111111111111")

        self.page.locator(
            "[data-qa='cvc']"
        ).fill("123")

        self.page.locator(
            "[data-qa='expiry-month']"
        ).fill("12")

        self.page.locator(
            "[data-qa='expiry-year']"
        ).fill("2030")

        self.page.locator(
            "[data-qa='pay-button']"
        ).click()

        self.page.wait_for_url(
            "**/payment_done/**",
            timeout=20000
        )

        expect(
            self.page.get_by_role(
                "heading",
                name="Order Placed!",
                exact=True
            )
        ).to_be_visible(timeout=15000)

    # Click Continue after successful payment
    def continue_after_order(self):
        continue_link = self.page.get_by_role(
            "link",
            name="Continue",
            exact=True
        )

        expect(continue_link).to_be_visible(timeout=10000)
        dismiss_overlays(self.page)
        continue_link.click()

        # The site can append a fragment such as #google_vignette to the URL,
        # so allow an optional fragment instead of an exact match.
        self.page.wait_for_url(
            re.compile(rf"^{re.escape(BASE_URL)}/?(#.*)?$"),
            timeout=15000
        )

    def verify_product_quantity(self, product_name, expected_quantity):
        row = self.cart_rows().filter(has_text=product_name)
        quantity = row.locator(".cart_quantity button")
        expect(quantity).to_have_text(str(expected_quantity))


    def open_test_cases(self):
        self.page.get_by_role("link", name="Test Cases").click()
        expect(
        self.page.get_by_role("heading", name="Test Cases")
        ).to_be_visible(timeout=15000)