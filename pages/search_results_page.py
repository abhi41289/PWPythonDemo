# search_results_page.py
"""Page Object Model class for the Search Results Page."""

from playwright.sync_api import Locator, Page

from pages.product_page import ProductPage


class SearchResultsPage:
    """Page Object Model class for the Search Results Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.search_page_header: Locator = page.locator("#content h1")
        self.search_products: Locator = page.locator(".product-layout h4 a, .product-thumb h4 a")
        self.txt_no_results: Locator = page.locator("#content p:has-text('There is no product that matches')")

    # ===== Page Header =====

    def get_search_results_page_header(self) -> Locator:
        """Return header locator of the search results page."""
        return self.search_page_header

    # ===== Product Verification =====

    def get_product_locator_by_name(self, product_name: str) -> Locator:
        """Return the locator for a product title link matching product_name."""
        return self.page.locator(".product-layout h4 a, .product-thumb h4 a", has_text=product_name)

    def is_product_exist(self, product_name: str) -> bool:
        """Check whether a specific product is displayed in search results."""
        product = self.get_product_locator_by_name(product_name)
        return product.count() > 0

    # ===== Product Selection =====

    def select_product(self, product_name: str) -> ProductPage:
        """Select product by name and navigate to ProductPage."""
        self.get_product_locator_by_name(product_name).first.click()
        return ProductPage(self.page)

    # ===== Product Count & Status =====

    def get_product_count(self) -> int:
        """Return total count of products found in search results."""
        return self.search_products.count()

    def get_no_results_message(self) -> Locator:
        """Return locator for the empty search results message."""
        return self.txt_no_results
