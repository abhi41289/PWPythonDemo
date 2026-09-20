# login_page.py
"""Page Object Model class for the Login Page."""

from playwright.sync_api import Locator, Page


class LoginPage:
    """Page Object Model class for the Login Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        self.txt_email_address: Locator = page.locator('#input-email')
        self.txt_password: Locator = page.locator('#input-password')
        self.btn_login: Locator = page.locator('input[value="Login"]')
        self.txt_error_message: Locator = page.locator('.alert.alert-danger')
        self.lnk_forgotten_password: Locator = page.locator('a:has-text("Forgotten Password")')

    # ===== Action Methods =====

    def set_email(self, email: str) -> "LoginPage":
        """Enter the email address in the Email field."""
        self.txt_email_address.fill(email)
        return self

    def set_password(self, password: str) -> "LoginPage":
        """Enter the password in the Password field."""
        self.txt_password.fill(password)
        return self

    def click_login(self):
        """Click the Login button."""
        self.btn_login.click()

    def login(self, email: str, password: str):
        """Perform the complete login operation: fill credentials and submit."""
        self.set_email(email)
        self.set_password(password)
        self.click_login()

    def get_login_error(self) -> Locator:
        """Return the error banner locator when authentication fails."""
        return self.txt_error_message

    def get_login_error_text(self) -> str:
        """Return text of the login error message."""
        return self.txt_error_message.inner_text().strip()
