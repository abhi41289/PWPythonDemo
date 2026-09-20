"""Data-Driven Test Suite: User Authentication with JSON and CSV Datasets."""

import pytest
from playwright.sync_api import Page, expect

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from utilities.data_reader_util import read_csv_data, read_json_data

# Load test datasets
json_records = read_json_data("testdata/logindata.json")
csv_records = read_csv_data("testdata/logindata.csv")


@pytest.mark.ui
@pytest.mark.datadriven
@pytest.mark.regression
@pytest.mark.parametrize(
    "test_name, email, password, expected",
    json_records,
    ids=[record[0] for record in json_records],
)
def test_login_data_driven_json(page: Page, test_name: str, email: str, password: str, expected: str):
    """Verify login authentication against multiple scenarios loaded from JSON testdata fixture."""
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(email, password)

    if expected.lower() == "success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible()
        # Clean up session by logging out
        my_account_page.click_logout()
    else:
        expect(login_page.get_login_error()).to_be_visible()


@pytest.mark.ui
@pytest.mark.datadriven
@pytest.mark.regression
@pytest.mark.parametrize(
    "test_name, email, password, expected",
    csv_records,
    ids=[record[0] for record in csv_records],
)
def test_login_data_driven_csv(page: Page, test_name: str, email: str, password: str, expected: str):
    """Verify login authentication against multiple scenarios loaded from CSV testdata fixture."""
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(email, password)

    if expected.lower() == "success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible()
        my_account_page.click_logout()
    else:
        expect(login_page.get_login_error()).to_be_visible()
