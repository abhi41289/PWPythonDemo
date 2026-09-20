"""Shared pytest fixtures for deployed Playwright tests.

The fixture intentionally has no default target URL: interview demos and CI runs
must state which environment they are exercising.
"""

import os
from pathlib import Path

import pytest
from playwright.sync_api import Browser, Page, sync_playwright


def pytest_addoption(parser):
    """Register portable browser options for end-to-end test runs."""
    parser.addoption("--base-url", default=os.getenv("BASE_URL"), help="Storefront URL to test")
    parser.addoption(
        "--browser",
        choices=("chromium", "firefox", "webkit"),
        default="chromium",
        help="Browser engine for end-to-end tests",
    )
    parser.addoption("--headed", action="store_true", help="Show the browser window")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Expose test outcomes to fixtures so failures can collect evidence."""
    outcome = yield
    setattr(item, "rep_{}".format(call.when), outcome.get_result())


@pytest.fixture
def base_url(request):
    """Return the selected target URL or skip browser tests deliberately."""
    target = request.config.getoption("base_url")
    if not target:
        pytest.skip("Set BASE_URL or pass --base-url to run end-to-end tests.")
    return target.rstrip("/")


@pytest.fixture
def page(request, base_url) -> Page:
    """Yield an isolated page and save a screenshot plus trace after failures."""
    browser_name = request.config.getoption("browser")
    headed = request.config.getoption("headed")
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, browser_name)
        browser: Browser = browser_type.launch(headless=not headed)
        context = browser.new_context()
        context.tracing.start(screenshots=True, snapshots=True, sources=True)
        browser_page = context.new_page()
        browser_page.goto(base_url, wait_until="domcontentloaded")
        yield browser_page

        failed = getattr(request.node, "rep_call", None)
        artifact_dir = Path("test-results")
        artifact_dir.mkdir(exist_ok=True)
        if failed and failed.failed:
            screenshot_path = artifact_dir / "{}_failure.png".format(request.node.name)
            browser_page.screenshot(path=str(screenshot_path))
            context.tracing.stop(path=str(artifact_dir / "{}_trace.zip".format(request.node.name)))
        else:
            context.tracing.stop()
        context.close()
        browser.close()
