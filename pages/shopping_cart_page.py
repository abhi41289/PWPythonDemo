# shopping_cart_page.py
"""Page Object Model for the Shopping Cart Page."""

from playwright.sync_api import Locator, Page

from pages.checkout_page import CheckoutPage


class ShoppingCartPage:
    """Page Object Model for the Shopping Cart Page.

    Provides web element locators and reusable actions for cart interactions.
    """

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        # Total price in the checkout/cart totals table
        self.lbl_total_price: Locator = page.locator(
            "table:has(strong:has-text('Total:')) tr:has(strong:has-text('Total:')) td:last-child"
        )

        # Checkout button navigating to checkout flow
        self.btn_checkout: Locator = page.locator("a.btn.btn-primary:has-text('Checkout')")

        # Cart content rows
        self.cart_items_table: Locator = page.locator("#content form table tbody tr")

        # Empty cart message
        self.txt_empty_cart: Locator = page.locator("#content p:has-text('Your shopping cart is empty!')")

    # ===== Methods =====

    def get_total_price(self) -> Locator:
        """Return the locator representing the total price element."""
        return self.lbl_total_price

    def get_total_price_text(self) -> str:
        """Return the trimmed text content of the total price."""
        return self.lbl_total_price.inner_text().strip()

    def click_on_checkout(self) -> CheckoutPage:
        """Click on the Checkout button and navigate to the Checkout Page."""
        self.btn_checkout.click()
        return CheckoutPage(self.page)

    def is_page_loaded(self) -> Locator:
        """Verify if the Shopping Cart page is successfully loaded."""
        return self.btn_checkout

    def is_product_in_cart(self, product_name: str) -> bool:
        """Check whether a product exists in the cart items table."""
        count = self.cart_items_table.count()
        for i in range(count):
            row = self.cart_items_table.nth(i)
            if product_name.lower() in row.inner_text().lower():
                return True
        return False
