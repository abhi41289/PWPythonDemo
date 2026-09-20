import re

import pytest
from playwright.sync_api import Page, expect

from config import Config
from pages.home_page import HomePage
from utilities.random_data_util import RandomDataUtil


@pytest.mark.ui
@pytest.mark.e2e
@pytest.mark.regression
def test_complete_e2e_guest_checkout_flow(page: Page):
    """Flagship E2E Workflow:

    Search -> Add to Cart -> Verify Cart -> Guest Checkout -> Place Order -> Verify Confirmation.
    """
    home_page = HomePage(page)
    random_data = RandomDataUtil()

    # Step 1: Search and select target product
    results_page = home_page.search_for_product(Config.checkout_product_name)
    product_page = results_page.select_product(Config.checkout_product_name)
    expect(product_page.lbl_product_title).to_be_visible()

    # Step 2: Add to Cart & verify confirmation alert
    product_page.add_product_to_cart(quantity="1")
    expect(product_page.get_confirmation_message()).to_be_visible()
    expect(product_page.get_confirmation_message()).to_contain_text("Success: You have added")

    # Step 3: Navigate to Shopping Cart
    product_page.click_items_to_navigate_to_cart()
    cart_page = product_page.click_view_cart()
    expect(cart_page.is_page_loaded()).to_be_visible()
    assert cart_page.is_product_in_cart(Config.checkout_product_name)

    # Step 4: Proceed to Checkout
    checkout_page = cart_page.click_on_checkout()
    expect(page).to_have_url(re.compile(r".*checkout/checkout.*"))

    # Step 5: Checkout as Guest
    checkout_page.choose_guest_checkout()

    # Step 6: Fill Guest Personal & Billing Details
    checkout_page.fill_guest_details(
        first_name=random_data.get_first_name(),
        last_name=random_data.get_last_name(),
        email=random_data.get_email(),
        phone="9876543210",
        address1="123 Automation Way",
        city="San Jose",
        pin="95112",
        country="United States",
        state="California",
    )
    checkout_page.click_continue_guest()

    # Step 7: Delivery Method
    checkout_page.set_delivery_method_comment("Interview Demo: Please leave at doorstep.")
    checkout_page.click_continue_delivery_method()

    # Step 8: Payment Method & Terms
    checkout_page.select_terms_and_conditions()
    checkout_page.click_continue_payment_method()

    # Step 9: Confirm Order
    expect(checkout_page.btn_conf_order).to_be_visible()
    checkout_page.click_confirm_order()

    # Step 10: Verify Final Confirmation
    expect(checkout_page.get_order_confirmation_heading()).to_be_visible(timeout=15000)
    expect(checkout_page.get_order_confirmation_heading()).to_have_text("Your order has been placed!")
