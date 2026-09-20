"""UI Test Suite: User Registration and Account Creation."""

import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utilities.random_data_util import RandomDataUtil


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
def test_successful_user_registration(page: Page):
    """Verify that a new user can register successfully with dynamically generated credentials."""
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    home_page.click_my_account()
    home_page.click_register()

    random_data = RandomDataUtil()
    password = random_data.get_password(length=12)

    user_payload = {
        "first_name": random_data.get_first_name(),
        "last_name": random_data.get_last_name(),
        "email": random_data.get_email(),
        "telephone": "9876543210",
        "password": password,
        "confirm_password": password,
    }

    registration_page.complete_registration(user_payload, accept_policy=True)

    expect(registration_page.get_confirmation_msg()).to_be_visible()
    expect(registration_page.get_confirmation_msg()).to_have_text("Your Account Has Been Created!")


@pytest.mark.ui
@pytest.mark.regression
def test_registration_fails_without_privacy_policy_agreement(page: Page):
    """Verify validation alert appears when user fails to accept the privacy policy."""
    home_page = HomePage(page)
    registration_page = RegistrationPage(page)

    home_page.click_my_account()
    home_page.click_register()

    random_data = RandomDataUtil()
    password = random_data.get_password()

    user_payload = {
        "first_name": random_data.get_first_name(),
        "last_name": random_data.get_last_name(),
        "email": random_data.get_email(),
        "telephone": "1234567890",
        "password": password,
        "confirm_password": password,
    }

    # Submit without accepting policy
    registration_page.complete_registration(user_payload, accept_policy=False)

    expect(registration_page.get_warning_msg()).to_be_visible()
    expect(registration_page.get_warning_msg()).to_contain_text("Warning: You must agree to the Privacy Policy!")
