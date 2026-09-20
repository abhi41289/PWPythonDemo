"""A portable browser smoke test for an OpenCart-compatible storefront."""

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.smoke
def test_storefront_home_page_is_available(page):
    """Confirm the deployed storefront loads and exposes account navigation."""
    home_page = HomePage(page)
    assert home_page.get_home_page_title()
    expect(home_page.lnk_my_account.first).to_be_visible()
