# home_page.py
"""Page Object Model class for the Home / Landing Page."""

from playwright.sync_api import Locator, Page

from pages.search_results_page import SearchResultsPage


class HomePage:
    """Page Object Model class for the Storefront Home Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.lnk_my_account: Locator = page.locator('a[title="My Account"], span:has-text("My Account")')
        self.lnk_register: Locator = page.locator('ul.dropdown-menu a:has-text("Register")')
        self.lnk_login: Locator = page.locator('ul.dropdown-menu a:has-text("Login")')
        self.txt_search_box: Locator = page.locator('input[name="search"]')
        self.btn_search: Locator = page.locator('#search button[type="button"]')
        self.lbl_logo: Locator = page.locator('#logo a')

    # ===== Action Methods =====

    def get_home_page_title(self) -> str:
        """Return the title of the Home Page."""
        return self.page.title()

    def click_my_account(self):
        """Click on the 'My Account' dropdown toggle."""
        self.lnk_my_account.first.click()

    def click_register(self):
        """Click on the 'Register' link under My Account dropdown."""
        self.lnk_register.click()

    def click_login(self):
        """Click on the 'Login' link under My Account dropdown."""
        self.lnk_login.click()

    def enter_product_name(self, product_name: str):
        """Enter the product name into the search input box."""
        self.txt_search_box.fill(product_name)

    def click_search(self) -> SearchResultsPage:
        """Click on the search button and return the SearchResultsPage."""
        self.btn_search.click()
        return SearchResultsPage(self.page)

    def search_for_product(self, product_name: str) -> SearchResultsPage:
        """Convenience method to search for a product and navigate to results."""
        self.enter_product_name(product_name)
        return self.click_search()
