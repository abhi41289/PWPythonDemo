"""UI Test Suite: Product Search & Catalog Browsing."""

import pytest
from playwright.sync_api import Page, expect

from config import Config
from pages.home_page import HomePage


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.regression
def test_search_for_existing_product(page: Page):
    """Verify that searching for an existing product returns matching results."""
    home_page = HomePage(page)

    results_page = home_page.search_for_product(Config.product_name)

    expect(results_page.get_search_results_page_header()).to_be_visible()
    assert results_page.get_product_count() > 0
    assert results_page.is_product_exist(Config.product_name)


@pytest.mark.ui
@pytest.mark.regression
def test_search_for_non_existent_product(page: Page):
    """Verify that searching for an unknown item displays the appropriate empty state message."""
    home_page = HomePage(page)

    results_page = home_page.search_for_product("ProductThatDoesNotExist12345")

    expect(results_page.get_no_results_message()).to_be_visible()
    expect(results_page.get_no_results_message()).to_contain_text(
        "There is no product that matches the search criteria."
    )


@pytest.mark.ui
@pytest.mark.regression
def test_navigate_to_product_detail_page(page: Page):
    """Verify that clicking a search result navigates to its Product Detail Page."""
    home_page = HomePage(page)

    results_page = home_page.search_for_product(Config.product_name)
    product_page = results_page.select_product(Config.product_name)

    expect(product_page.lbl_product_title).to_be_visible()
    assert Config.product_name.lower() in product_page.get_product_title().lower()
