"""A portable browser smoke test for an OpenCart-compatible storefront."""

import pytest

from pages.home_page import HomePage


@pytest.mark.e2e
def test_storefront_home_page_is_available(page):
    """Confirm the deployed storefront loads and exposes account navigation."""
    home_page = HomePage(page)
    assert home_page.get_home_page_title()
    assert home_page.lnk_my_account.is_visible()
