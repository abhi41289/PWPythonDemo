"""UI Test Suite: Shadow DOM Automation Showcase."""

import pytest
from playwright.sync_api import Page, expect


@pytest.mark.ui
def test_shadow_dom_piercing(page: Page):
    """Demonstrate Playwright's native ability to pierce open Shadow DOM roots.

    Unlike Selenium which traditionally required JavaScript executor or shadowRoot calls,
    Playwright pierces open shadow roots transparently using standard CSS/text locators.
    """
    page.goto("https://the-internet.herokuapp.com/shadowdom")

    # Locate shadow host element
    shadow_host = page.locator("my-paragraph").first
    expect(shadow_host).to_be_visible()

    # Directly pierce into shadow DOM elements and slotted nodes
    slotted_text = page.locator("my-paragraph span")
    expect(slotted_text).to_be_visible()
    expect(slotted_text).to_have_text("Let's have some different text!")

    # Verify shadow root paragraph style element
    shadow_content = page.locator("my-paragraph li").first
    expect(shadow_content).to_be_visible()
