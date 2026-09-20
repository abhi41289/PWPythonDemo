# logout_page.py
"""Page Object Model class for the Logout Page."""

from playwright.sync_api import Locator, Page


class LogoutPage:
    """Page Object Model class for the Logout Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.lbl_logout_heading: Locator = page.locator('#content h1:has-text("Account Logout")')
        self.btn_continue: Locator = page.locator('a.btn.btn-primary:has-text("Continue")')

    # ===== Action Methods =====

    def click_continue(self):
        """Click the 'Continue' button after logging out, redirecting to Home."""
        self.btn_continue.click()

    def get_continue_button(self) -> Locator:
        """Return the Continue button locator."""
        return self.btn_continue

    def get_logout_heading(self) -> Locator:
        """Return the Logout confirmation heading locator."""
        return self.lbl_logout_heading
