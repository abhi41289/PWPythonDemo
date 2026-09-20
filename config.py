"""Central application and framework configuration."""

import os

from dotenv import load_dotenv

# Load optional .env file
load_dotenv()


class Config:
    """Storefront & API test configuration settings."""

    # Base URLs
    BASE_URL: str = os.getenv("BASE_URL", "https://tutorialsninja.com/demo")
    API_BASE_URL: str = os.getenv("API_BASE_URL", "https://restful-booker.herokuapp.com")

    # Timeouts
    DEFAULT_TIMEOUT: int = int(os.getenv("DEFAULT_TIMEOUT", "10000"))  # ms
    PAGE_LOAD_TIMEOUT: int = int(os.getenv("PAGE_LOAD_TIMEOUT", "30000"))  # ms

    # UI Test Credentials (OpenCart / TutorialsNinja Demo)
    email: str = os.getenv("TEST_EMAIL", "test_automation_abhishek@gmail.com")
    password: str = os.getenv("TEST_PASSWORD", "Test@1234")

    invalid_email: str = "pavanol123@abc.com"
    invalid_password: str = "test@123xyz"

    # Product Test Data
    product_name: str = "MacBook"
    checkout_product_name: str = "HP LP3065"
    product_quantity: str = "1"
    total_price: str = "$602.00"

    # API Test Credentials (RESTful Booker)
    API_USERNAME: str = os.getenv("API_USERNAME", "admin")
    API_PASSWORD: str = os.getenv("API_PASSWORD", "password123")
