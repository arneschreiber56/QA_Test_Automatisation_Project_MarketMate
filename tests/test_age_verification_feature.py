"""
Testsuite for the ShopPage page object and the age verification feature of
the grocery shop MarketMate website.

Verifies that the age verification feature works as expected and automizes the
test cases defined in the test analysis documentation.
"""

import pytest
from time import sleep as sleep

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.shop_page import ShopPage
from utils.constants import SHOP_URL, CORONA_URL
from utils.test_data import (
    CURRENT_DATE_FOR_BIRTHDATE,
    EMPTY_BIRTHDATE,
    FUTURE_BIRTHDATE,
    INVALID_CHARACTERS_BIRTHDATE,
    INVALID_LENGTH_BIRTHDATE,
    INVALID_US_BIRTHDATE,
    UNDERAGE_BIRTHDATE,
    VALID_BIRTHDATE_18_PLUS_1_DAY,
    VALID_BIRTHDATE_EXACTLY_18
)

@pytest.mark.parametrize(
    "invalid_birthdate",
    [
        UNDERAGE_BIRTHDATE,
        INVALID_US_BIRTHDATE,
        INVALID_CHARACTERS_BIRTHDATE,
        INVALID_LENGTH_BIRTHDATE,
        EMPTY_BIRTHDATE,
        FUTURE_BIRTHDATE,
        CURRENT_DATE_FOR_BIRTHDATE
    ]
)
def test_age_verification_underage(driver: WebDriver, invalid_birthdate: str) -> None:
    """
    Test Case 1, 2, 4, 5, 6, 7, 8: Negative path - Customer Role enters an
    invalid birthdate, e.g., indicating an age below 18 or wrong syntax,
    confirms the form, and cannot view alcoholic products in the alcohol category
    or via search.
    :param driver: WebDriver object, invalid_birthdate: str of date in various
        formats
    :return: None
    """
    # Instanciate an instance of the ShopPage Class for testing the at
    # the shop page:
    shop_page = ShopPage(driver)

    # Step 1: Goto the Shop Page:
    shop_page.open_url(SHOP_URL)

    # Step 2: Confirm the Age Verification Request and enter the invalid
    # birthdate for a customer and confirm:
    shop_page.enter_birthdate(invalid_birthdate)
    shop_page.confirm_birthdate()

    # Step 3: Show the alcoholic products at the Shop Page by clicking on the
    # alcohol category navigation link:
    shop_page.open_alcohol_category()

    # Step 4: Confirm that the underage notice is visible preventing viewing
    # alcoholic products:
    assert WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(shop_page.UNDERAGE_NOTICE_LOCATOR)
    ).text == "Underage Notice"


@pytest.mark.parametrize(
    "valid_birthdate",
    [
        VALID_BIRTHDATE_18_PLUS_1_DAY,
        VALID_BIRTHDATE_EXACTLY_18
    ]
)
def test_age_verification_adult(driver: WebDriver, valid_birthdate) -> None:
    """
    Test Case 3, 9: Happy path - Customer Role enters a valid birthdate of exactly
    or of 1 day older than 18, confirms the form, and can view alcohol products
    in the alcohol category.
    :param
        driver: Webdriver object,
        valid_birthdate: str of date in DD-MM-YYYY format.
    :return: None
    """
    # Instanciate an instance of the ShopPage Class for testing the at
    # the shop page:
    shop_page = ShopPage(driver)

    # Step 1: Goto the Shop Page:
    shop_page.open_url(SHOP_URL)

    # Step 2: Confirm the Age Verification Request and enter the birthdate for an
    # underage person and confirm:
    shop_page.enter_birthdate(valid_birthdate)
    sleep(1)
    shop_page.confirm_birthdate()
    sleep(1)

    # Step 3: Show the alcoholic products at the Shop Page by clicking on the
    # alcohol category navigation link.
    shop_page.open_alcohol_category()
    sleep(1)

    # Step 4: Confirm that the alcoholic products section is displayed and
    # alcoholic products are visible:
    assert WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(shop_page.ALCOHOL_PRODUCT_CIDER_LOCATOR)
    ).is_displayed()

@pytest.mark.xfail(
    reason=(
            "Known bug: it is possible to bypass age verification by "
            "using the search function for alcoholic products."
    ),
    strict=True
)
def test_direct_alcohol_product_access_failing(driver: WebDriver) -> None:
    """
    Test Case 10: Negative path - Customer without age verification attempts
    to access an alcoholic product directly via product URL. The system blocks
    access to the product detail page and prevents adding the product to the
    cart.
    :param driver: WebDriver object.
    :return: None.
    """
    # Instanciate an instance of the ShopPage Class for testing the at
    # the shop page:
    shop_page = ShopPage(driver)

    # Step 1: Go directly to the Corona Extra product page via entering URL:
    shop_page.open_url(CORONA_URL)

    # Step 2: Confirm that the underage notice appears, preventing alcoholic
    # product information is displayed.
    assert WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(shop_page.UNDERAGE_NOTICE_LOCATOR)
    ).is_displayed()

