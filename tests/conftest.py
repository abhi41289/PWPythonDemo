"""Enterprise Pytest configuration and fixtures for Playwright Web & API Automation."""

from pathlib import Path
from typing import Generator

import pytest
from playwright.sync_api import APIRequestContext, Browser, BrowserContext, Page, Playwright, sync_playwright

from api_client.auth_client import AuthClient
from api_client.booking_client import BookingClient
from config import Config
from utilities.logger_util import get_logger

try:
    import allure
except ImportError:
    allure = None

logger = get_logger("PytestConfig")


# ============================================================================
# CLI OPTIONS REGISTRATION
# ============================================================================
def pytest_addoption(parser):
    """Register custom command-line options for test execution."""
    parser.addoption(
        "--base-url",
        default=Config.BASE_URL,
        help="Target storefront URL (defaults to Config.BASE_URL)",
    )
    parser.addoption(
        "--api-base-url",
        default=Config.API_BASE_URL,
        help="Target API URL (defaults to Config.API_BASE_URL)",
    )
    parser.addoption(
        "--browser-name",
        action="store",
        dest="browser_name",
        choices=("chromium", "firefox", "webkit"),
        default="chromium",
        help="Browser engine to execute UI tests against",
    )
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Run browser in visible (headed) mode",
    )
    parser.addoption(
        "--video",
        choices=("off", "on", "retain-on-failure"),
        default="retain-on-failure",
        help="Record video for test runs",
    )
    parser.addoption(
        "--screenshot",
        choices=("off", "on", "only-on-failure"),
        default="only-on-failure",
        help="Capture screenshots for test runs",
    )
    parser.addoption(
        "--tracing",
        choices=("off", "on", "retain-on-failure"),
        default="retain-on-failure",
        help="Capture Playwright execution trace",
    )


# ============================================================================
# TEST EXECUTION REPORTING HOOK
# ============================================================================
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Capture test execution results to facilitate failure artifact collection."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


# ============================================================================
# ENVIRONMENT FIXTURES
# ============================================================================
@pytest.fixture(scope="session")
def base_url(request) -> str:
    """Return the selected target storefront URL."""
    url = request.config.getoption("base_url") or Config.BASE_URL
    return url.rstrip("/")


@pytest.fixture(scope="session")
def api_base_url(request) -> str:
    """Return the selected target API URL."""
    url = request.config.getoption("api_base_url") or Config.API_BASE_URL
    return url.rstrip("/")


# ============================================================================
# BROWSER & UI FIXTURES
# ============================================================================
@pytest.fixture(scope="session")
def playwright_instance() -> Generator[Playwright, None, None]:
    """Provide a session-scoped Playwright instance."""
    with sync_playwright() as playwright:
        yield playwright


@pytest.fixture(scope="function")
def browser_context(request, playwright_instance: Playwright) -> Generator[BrowserContext, None, None]:
    """Provide an isolated BrowserContext per test with video, tracing, and multi-browser support."""
    browser_name = request.config.getoption("browser_name")
    headed = request.config.getoption("headed")
    video_option = request.config.getoption("video")
    tracing_option = request.config.getoption("tracing")

    browser_type = getattr(playwright_instance, browser_name)
    browser: Browser = browser_type.launch(headless=not headed)

    context_kwargs = {}
    if video_option in ("on", "retain-on-failure"):
        video_dir = Path("reports/videos")
        video_dir.mkdir(parents=True, exist_ok=True)
        context_kwargs["record_video_dir"] = str(video_dir)

    context = browser.new_context(**context_kwargs)

    if tracing_option in ("on", "retain-on-failure"):
        context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield context

    # Post-test failure triage and artifact capture
    test_failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    test_name = request.node.name

    if tracing_option in ("on", "retain-on-failure"):
        if test_failed or tracing_option == "on":
            trace_dir = Path("reports/traces")
            trace_dir.mkdir(parents=True, exist_ok=True)
            trace_path = trace_dir / f"{test_name}_trace.zip"
            context.tracing.stop(path=str(trace_path))
            logger.info(f"Playwright trace saved: {trace_path}")
        else:
            context.tracing.stop()

    context.close()
    browser.close()


@pytest.fixture(scope="function")
def page(request, browser_context: BrowserContext, base_url: str) -> Generator[Page, None, None]:
    """Yield an isolated Page, navigate to base_url, and collect failure evidence."""
    screenshot_option = request.config.getoption("screenshot")
    browser_page = browser_context.new_page()

    logger.info(f"Opening browser page -> {base_url}")
    browser_page.goto(base_url, wait_until="domcontentloaded")

    yield browser_page

    test_failed = hasattr(request.node, "rep_call") and request.node.rep_call.failed
    test_name = request.node.name

    if test_failed and screenshot_option in ("on", "only-on-failure"):
        screenshot_dir = Path("reports/screenshots")
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        screenshot_path = screenshot_dir / f"{test_name}_failure.png"
        browser_page.screenshot(path=str(screenshot_path), full_page=True)
        logger.warning(f"Failure screenshot captured: {screenshot_path}")

        if allure:
            try:
                allure.attach.file(
                    str(screenshot_path),
                    name=f"{test_name}_failure_screenshot",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception as e:
                logger.warning(f"Could not attach screenshot to Allure: {e}")


# ============================================================================
# API AUTOMATION FIXTURES
# ============================================================================
@pytest.fixture(scope="session")
def api_request_context(playwright_instance: Playwright, api_base_url: str) -> Generator[APIRequestContext, None, None]:
    """Provide a fast, isolated API request context for Playwright API testing."""
    context = playwright_instance.request.new_context(
        base_url=api_base_url,
        extra_http_headers={"Content-Type": "application/json", "Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def auth_client(api_request_context: APIRequestContext, api_base_url: str) -> AuthClient:
    """Return an initialized AuthClient instance."""
    return AuthClient(api_request_context, base_url=api_base_url)


@pytest.fixture(scope="session")
def booking_client(api_request_context: APIRequestContext, api_base_url: str) -> BookingClient:
    """Return an initialized BookingClient instance."""
    return BookingClient(api_request_context, base_url=api_base_url)


@pytest.fixture(scope="session")
def auth_token(auth_client: AuthClient) -> str:
    """Generate and return an authentication token for the test session."""
    return auth_client.create_token()


@pytest.fixture
def sample_booking_payload() -> dict:
    """Generate a clean sample booking payload for testing."""
    return {
        "firstname": "Abhishek",
        "lastname": "Raj",
        "totalprice": 1200,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-10-01",
            "checkout": "2026-10-10",
        },
        "additionalneeds": "Late Checkout",
    }


@pytest.fixture
def registered_user(page: Page, base_url: str) -> dict:
    """Create a fresh user on the storefront and log out, returning valid credentials."""
    from pages.home_page import HomePage
    from pages.registration_page import RegistrationPage
    from utilities.random_data_util import RandomDataUtil

    home_page = HomePage(page)
    registration_page = RegistrationPage(page)
    random_data = RandomDataUtil()

    email = random_data.get_email()
    password = random_data.get_password(length=12)

    home_page.click_my_account()
    home_page.click_register()

    registration_page.complete_registration(
        {
            "first_name": random_data.get_first_name(),
            "last_name": random_data.get_last_name(),
            "email": email,
            "telephone": "9876543210",
            "password": password,
        },
        accept_policy=True,
    )

    # Log out from the auto-created session so the user can be logged in explicitly
    page.goto(f"{base_url}/index.php?route=account/logout")
    page.wait_for_load_state("domcontentloaded")

    return {"email": email, "password": password}
