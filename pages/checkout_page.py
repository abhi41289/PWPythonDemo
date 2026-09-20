# checkout_page.py
"""Page Object Model class for the Checkout Page."""

from playwright.sync_api import Locator, Page


class CheckoutPage:
    """Page Object Model class for the Checkout Page.

    Encapsulates accordion step navigation and form submissions.
    """

    def __init__(self, page: Page):
        self.page = page

        # Auto-accept any unexpected alerts during checkout
        self.page.on("dialog", lambda dialog: dialog.accept())

        # ===== Locators =====
        # Step 1: Checkout Options
        self.radio_guest: Locator = page.locator('input[value="guest"]')
        self.btn_continue: Locator = page.locator('#button-account')

        # Step 2: Billing / Account Details
        self.txt_first_name: Locator = page.locator('#input-payment-firstname')
        self.txt_last_name: Locator = page.locator('#input-payment-lastname')
        self.txt_email: Locator = page.locator('#input-payment-email')
        self.txt_telephone: Locator = page.locator('#input-payment-telephone')
        self.txt_address1: Locator = page.locator('#input-payment-address-1')
        self.txt_address2: Locator = page.locator('#input-payment-address-2')
        self.txt_city: Locator = page.locator('#input-payment-city')
        self.txt_pin: Locator = page.locator('#input-payment-postcode')
        self.drp_country: Locator = page.locator('#input-payment-country')
        self.drp_state: Locator = page.locator('#input-payment-zone')
        self.btn_continue_billing_address: Locator = page.locator('#button-payment-address')
        self.btn_continue_guest: Locator = page.locator('#button-guest')

        # Step 3: Delivery Details
        self.btn_continue_delivery_address: Locator = page.locator('#button-shipping-address')

        # Step 4: Delivery Method
        self.txt_delivery_method: Locator = page.locator('textarea[name="comment"]')
        self.btn_continue_shipping_address: Locator = page.locator('#button-shipping-method')

        # Step 5: Payment Method
        self.chkbox_terms: Locator = page.locator('input[name="agree"]')
        self.btn_continue_payment_method: Locator = page.locator('#button-payment-method')

        # Step 6: Confirm Order
        self.lbl_total_price: Locator = page.locator('table.table-bordered tfoot tr:last-child td:last-child')
        self.btn_conf_order: Locator = page.locator('#button-confirm')
        self.lbl_order_con_msg: Locator = page.locator('#content h1')

    # ===== Page Validation Methods =====

    def get_checkout_page_title(self) -> str:
        """Return the title of the Checkout page."""
        return self.page.title()

    # ===== Step 1: Checkout Options =====

    def choose_guest_checkout(self):
        """Select Guest Checkout option and expand billing details step."""
        self.radio_guest.check()
        self.btn_continue.click()
        # Ensure billing details panel is expanded if not auto-opened by OpenCart
        step2_toggle = self.page.locator("a[href='#collapse-payment-address']")
        if not self.txt_first_name.is_visible():
            step2_toggle.click()
            self.txt_first_name.wait_for(state="visible", timeout=5000)

    # ===== Step 2: Billing & Guest Details =====

    def fill_guest_details(
        self,
        first_name: str,
        last_name: str,
        email: str,
        phone: str,
        address1: str,
        city: str,
        pin: str,
        country: str = "United States",
        state: str = "California",
    ):
        """Fill all required fields for guest checkout."""
        self.txt_first_name.fill(first_name)
        self.txt_last_name.fill(last_name)
        self.txt_email.fill(email)
        self.txt_telephone.fill(phone)
        self.txt_address1.fill(address1)
        self.txt_city.fill(city)
        self.txt_pin.fill(pin)
        self.drp_country.select_option(label=country)
        self.drp_state.select_option(label=state)

    def click_continue_guest(self):
        """Click Continue after entering guest personal/billing details."""
        self.btn_continue_guest.click()
        # OpenCart accordion animation: wait for shipping method panel
        step4_toggle = self.page.locator("a[href='#collapse-shipping-method']")
        if not self.btn_continue_shipping_address.is_visible():
            step4_toggle.click()
            self.btn_continue_shipping_address.wait_for(state="visible", timeout=5000)

    def click_continue_billing_address(self):
        """Click Continue after entering billing address for logged-in user."""
        self.btn_continue_billing_address.click()

    def click_continue_delivery_address(self):
        """Click Continue after confirming delivery address."""
        self.btn_continue_delivery_address.click()

    # ===== Step 4: Delivery Method =====

    def set_delivery_method_comment(self, message: str):
        """Enter comments for the delivery method."""
        self.txt_delivery_method.fill(message)

    def click_continue_delivery_method(self):
        """Click Continue after selecting delivery method."""
        self.btn_continue_shipping_address.click()
        # Ensure payment method panel is open
        step5_toggle = self.page.locator("a[href='#collapse-payment-method']")
        if not self.btn_continue_payment_method.is_visible():
            step5_toggle.click()
            self.btn_continue_payment_method.wait_for(state="visible", timeout=5000)

    # ===== Step 5: Payment Method =====

    def select_terms_and_conditions(self):
        """Accept the terms and conditions checkbox."""
        self.chkbox_terms.check()

    def click_continue_payment_method(self):
        """Click Continue after selecting payment method."""
        self.btn_continue_payment_method.click()
        # Ensure confirm order panel is open
        step6_toggle = self.page.locator("a[href='#collapse-checkout-confirm']")
        if not self.btn_conf_order.is_visible():
            step6_toggle.click()
            self.btn_conf_order.wait_for(state="visible", timeout=5000)

    # ===== Step 6: Confirm Order =====

    def get_total_price_before_confirm(self) -> Locator:
        """Return the locator for the total price element in order confirmation."""
        return self.lbl_total_price

    def click_confirm_order(self):
        """Click Confirm Order to finalize the purchase and wait for redirect."""
        self.btn_conf_order.click()

    def get_order_confirmation_heading(self) -> Locator:
        """Return the order confirmation heading locator."""
        return self.page.locator('#content h1')
