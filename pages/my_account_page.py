# my_account_page.py
"""Page Object Model class for the My Account Page."""

from playwright.sync_api import Locator, Page

from pages.logout_page import LogoutPage


class MyAccountPage:
    """Page Object Model class for the authenticated user's My Account page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.msg_heading: Locator = page.locator('#content h2:has-text("My Account")')
        self.lnk_logout: Locator = page.locator('a.list-group-item:has-text("Logout")')
        self.lnk_edit_account: Locator = page.locator('a:has-text("Edit your account information")')

    # ===== Page Validation Methods =====

    def get_my_account_page_heading(self) -> Locator:
        """Return the locator for the 'My Account' page heading."""
        return self.msg_heading

    def is_heading_visible(self) -> bool:
        """Check if My Account heading is visible."""
        return self.msg_heading.is_visible()

    # ===== Logout Action =====

    def click_logout(self) -> LogoutPage:
        """Click on the 'Logout' link and return LogoutPage instance."""
        self.lnk_logout.first.click()
        return LogoutPage(self.page)

    # ===== Page Title Verification =====

    def get_page_title(self) -> str:
        """Return current page title."""
        return self.page.title()
