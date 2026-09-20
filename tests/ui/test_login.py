"""UI Test Suite: User Authentication & Session Management."""

import pytest
from playwright.sync_api import Page, expect

from config import Config
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage


@pytest.mark.ui
@pytest.mark.regression
def test_invalid_user_login(page: Page):
    """Verify that submitting invalid credentials triggers a visible warning banner."""
    home_page = HomePage(page)
    login_page = LoginPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(Config.invalid_email, Config.invalid_password)

    expect(login_page.get_login_error()).to_be_visible()
    expect(login_page.get_login_error()).to_contain_text("Warning: No match for E-Mail Address and/or Password.")


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
def test_valid_user_login(page: Page, registered_user: dict):
    """Verify that a registered user can log in and view their account dashboard."""
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(registered_user["email"], registered_user["password"])

    expect(my_account_page.get_my_account_page_heading()).to_be_visible()
    assert "My Account" in page.title()


@pytest.mark.ui
@pytest.mark.regression
def test_user_logout(page: Page, registered_user: dict):
    """Verify that an authenticated user can successfully log out of their session."""
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    # Log in first with dynamic user
    home_page.click_my_account()
    home_page.click_login()
    login_page.login(registered_user["email"], registered_user["password"])
    expect(my_account_page.get_my_account_page_heading()).to_be_visible()

    # Log out
    logout_page = my_account_page.click_logout()
    expect(logout_page.get_logout_heading()).to_be_visible()

    logout_page.click_continue()
    assert home_page.get_home_page_title()
