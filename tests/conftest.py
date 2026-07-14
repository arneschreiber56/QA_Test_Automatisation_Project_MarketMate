import pytest
from datetime import datetime
from pathlib import Path
from selenium import webdriver

from utils.constants import DEFAULT_TIMEOUT
from utils.helpers import (
    generate_randomized_full_name,
    generate_user_email_for_login
)
from utils.test_data import (
    BASE_USERNAME,
    BASE_EMAIL_DOMAIN,
    FULL_NAME,
    PSWD
)


@pytest.fixture(scope="function")
def driver() -> webdriver:
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(DEFAULT_TIMEOUT)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def customer_data() -> dict:
    """
    Creates unique customer data for each test function.

    A randomized full name and timestamp-based email address prevent
    collisions during repeated customer registrations.
    """
    return {
        "full_name": generate_randomized_full_name(FULL_NAME),
        "email": generate_user_email_for_login(
            BASE_USERNAME,
            BASE_EMAIL_DOMAIN
        ),
        "password": PSWD
    }


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            screenshots_dir = Path("screenshots")
            screenshots_dir.mkdir(exist_ok=True)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_path = screenshots_dir / f"{timestamp}_{item.name}.png"

            driver.save_screenshot(str(file_path))