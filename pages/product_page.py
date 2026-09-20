# product_page.py
"""Page Object Model class for the Product Detail Page."""

from playwright.sync_api import Locator, Page

from pages.shopping_cart_page import ShoppingCartPage


class ProductPage:
    """Page Object Model class for the Product Detail Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.txt_quantity: Locator = page.locator('input[name="quantity"]')
        self.btn_add_to_cart: Locator = page.locator('#button-cart')
        self.cnf_msg: Locator = page.locator('.alert.alert-success')
        self.btn_items: Locator = page.locator('#cart')
        self.lnk_view_cart: Locator = page.locator('a:has-text("View Cart")')
        self.lbl_product_title: Locator = page.locator('#content h1')
        self.lbl_product_price: Locator = page.locator('#content h2')

    # ===== Quantity Methods =====

    def set_quantity(self, qty: str):
        """Set the desired product quantity before adding to cart."""
        self.txt_quantity.fill("")
        self.txt_quantity.fill(qty)

    # ===== Add to Cart Methods =====

    def add_to_cart(self):
        """Click the 'Add to Cart' button."""
        self.btn_add_to_cart.click()

    def get_confirmation_message(self) -> Locator:
        """Return the alert notification locator after adding to cart."""
        return self.cnf_msg

    def get_product_title(self) -> str:
        """Return product title text."""
        return self.lbl_product_title.inner_text().strip()

    # ===== Navigate to Shopping Cart =====

    def click_items_to_navigate_to_cart(self):
        """Click the top-right cart button to open the cart dropdown."""
        self.btn_items.click()

    def click_view_cart(self) -> ShoppingCartPage:
        """Click the 'View Cart' link inside the cart dropdown."""
        self.lnk_view_cart.click()
        return ShoppingCartPage(self.page)

    def add_product_to_cart(self, quantity: str = "1"):
        """Convenience method to set quantity and click add to cart."""
        self.set_quantity(quantity)
        self.add_to_cart()
