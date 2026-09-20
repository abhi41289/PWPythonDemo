# registration_page.py
"""Page Object Model class for the Registration Page."""

from typing import Dict

from playwright.sync_api import Locator, Page


class RegistrationPage:
    """Page Object Model class for the User Registration Page."""

    def __init__(self, page: Page):
        self.page = page

        # ===== Locators =====
        # Input fields
        self.txt_firstname: Locator = page.locator('#input-firstname')
        self.txt_lastname: Locator = page.locator('#input-lastname')
        self.txt_email: Locator = page.locator('#input-email')
        self.txt_telephone: Locator = page.locator('#input-telephone')
        self.txt_password: Locator = page.locator('#input-password')
        self.txt_confirm_password: Locator = page.locator('#input-confirm')

        # Checkbox and buttons
        self.chk_policy: Locator = page.locator('input[name="agree"]')
        self.btn_continue: Locator = page.locator('input[value="Continue"]')

        # Feedback & Confirmation messages
        self.msg_confirmation: Locator = page.locator('h1:has-text("Your Account Has Been Created!")')
        self.msg_warning: Locator = page.locator('.alert.alert-danger')
        self.field_errors: Locator = page.locator('.text-danger')

    # ===== Action Methods =====

    def set_first_name(self, fname: str) -> "RegistrationPage":
        """Enter first name."""
        self.txt_firstname.fill(fname)
        return self

    def set_last_name(self, lname: str) -> "RegistrationPage":
        """Enter last name."""
        self.txt_lastname.fill(lname)
        return self

    def set_email(self, email: str) -> "RegistrationPage":
        """Enter email address."""
        self.txt_email.fill(email)
        return self

    def set_telephone(self, tel: str) -> "RegistrationPage":
        """Enter telephone number."""
        self.txt_telephone.fill(tel)
        return self

    def set_password(self, pwd: str) -> "RegistrationPage":
        """Enter password."""
        self.txt_password.fill(pwd)
        return self

    def set_confirm_password(self, pwd: str) -> "RegistrationPage":
        """Re-enter password for confirmation."""
        self.txt_confirm_password.fill(pwd)
        return self

    def set_privacy_policy(self) -> "RegistrationPage":
        """Check the privacy policy agreement checkbox."""
        self.chk_policy.check()
        return self

    def click_continue(self):
        """Click Continue button to submit registration."""
        self.btn_continue.click()

    def get_confirmation_msg(self) -> Locator:
        """Return account creation confirmation message locator."""
        return self.msg_confirmation

    def get_warning_msg(self) -> Locator:
        """Return warning banner locator (e.g. policy not accepted, existing email)."""
        return self.msg_warning

    def get_field_errors(self) -> Locator:
        """Return field-level validation error messages."""
        return self.field_errors

    # ===== Combined Workflow =====

    def complete_registration(self, user_data: Dict[str, str], accept_policy: bool = True):
        """Complete the full registration flow."""
        self.set_first_name(user_data["first_name"])
        self.set_last_name(user_data["last_name"])
        self.set_email(user_data["email"])
        self.set_telephone(user_data["telephone"])
        self.set_password(user_data["password"])
        self.set_confirm_password(user_data.get("confirm_password", user_data["password"]))

        if accept_policy:
            self.set_privacy_policy()

        self.click_continue()
