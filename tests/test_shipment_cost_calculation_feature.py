"""
Testsuite for the shipment cost calculation feature of the
MarketMate grocery store.

Verifies the empty-cart state, shipment cost equivalence partitions,
boundary values, and transitions across the free-shipment threshold.
"""
import pytest

from selenium.webdriver.remote.webdriver import WebDriver
from time import sleep

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.shop_page import ShopPage

from utils.constants import AUTH_URL, HOME_URL, CART_URL, SHOP_URL
from utils.test_data import (
    PRODUCT_FOR_SHIPMENT_TEST,
    QUANTITY_BELOW_SHIPMENT_THRESHOLD,
    QUANTITY_ABOVE_SHIPMENT_THRESHOLD,
    PRODUCT_TOTAL_BELOW_SHIPMENT_THRESHOLD,
    PRODUCT_TOTAL_ABOVE_SHIPMENT_THRESHOLD,
    SHIPMENT_COST_BELOW_THRESHOLD,
    SHIPMENT_COST_ABOVE_THRESHOLD,
    TOTAL_COST_BELOW_SHIPMENT_THRESHOLD,
    TOTAL_COST_ABOVE_SHIPMENT_THRESHOLD,
    VALID_BIRTHDATE_EXACTLY_18
)


def register_and_login_customer(
    driver: WebDriver,
    customer_data: dict
) -> HomePage:
    """
    Registers a new customer, logs in, and returns the redirected HomePage.
    """
    full_name = customer_data["full_name"]
    email = customer_data["email"]
    password = customer_data["password"]

    home_page = HomePage(driver)
    home_page.open_url(HOME_URL)
    assert home_page.check_url(HOME_URL)

    auth_page = home_page.click_for_goto_auth_page()
    assert auth_page.check_url(AUTH_URL)

    auth_page.open_signup_form()
    assert auth_page.check_for_signup_form()

    auth_page.signup(full_name, email, password)
    assert auth_page.check_for_login_form()

    home_page = auth_page.login(email, password)
    assert home_page.check_url(HOME_URL)

    return home_page


def open_verified_shop(
        driver: WebDriver,
        customer_data: dict
) -> ShopPage:
    """
    Registers and logs in a customer, opens the shop, completes the age
    verification, and returns the ShopPage.
    """
    register_and_login_customer(driver, customer_data)
    shop_page = ShopPage(driver)
    shop_page.open_url(SHOP_URL)
    assert shop_page.check_url(SHOP_URL)

    if shop_page.is_age_verification_displayed():
        shop_page.enter_birthdate(VALID_BIRTHDATE_EXACTLY_18)
        shop_page.confirm_birthdate()

    return shop_page


def add_shipment_product_and_open_cart(
    driver: WebDriver,
    customer_data: dict
) -> "CartPage":
    """
    Registers and logs in a customer, adds the shipment test product,
    opens the cart, and returns the CartPage.
    """
    shop_page = open_verified_shop(driver, customer_data)

    shop_page.add_product_to_cart(
        PRODUCT_FOR_SHIPMENT_TEST
    )



    home_page = HomePage(driver)
    cart_page = home_page.click_for_goto_cart_page()

    assert cart_page.check_url(CART_URL)
    assert (
        cart_page.get_product_title()
        == PRODUCT_FOR_SHIPMENT_TEST
    )

    return cart_page


# ----------------------------------------------------------------------
# Test Cases
# ----------------------------------------------------------------------

def test_empty_cart_displays_no_shipment_costs(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 1 — Empty-cart state transition test.

    A logged-in customer opens the cart without adding any products. The cart
    must display an empty-cart notification and no shipment costs.
    """
    # 1. Register and log in.
    home_page = register_and_login_customer(
        driver,
        customer_data
    )

    # 2. Open the empty cart.
    cart_page = home_page.click_for_goto_cart_page()

    assert cart_page.check_url(CART_URL)

    # 3. Verify the empty-cart state.
    assert cart_page.is_empty_cart_notice_visible()
    assert cart_page.is_empty_cart_description_visible()
    assert not cart_page.is_shipment_cost_visible()


def test_shipment_cost_is_five_euros_below_threshold(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 2 — Boundary value test below the shipment threshold.

    A customer sets the product quantity to a goods value slightly below
    20.00 euros. Shipment costs of 5.00 euros must be displayed.
    """
    # 1. Add the shipment test product and open the cart as a logged-in customer.
    cart_page = add_shipment_product_and_open_cart(driver, customer_data)

    # 2. Increase the quantity to the value below the threshold.
    cart_page.increase_product_quantity_to(
        QUANTITY_BELOW_SHIPMENT_THRESHOLD
    )

    # 3. Verify the product total and shipment calculation.
    sleep(1)
    assert (
        cart_page.get_product_quantity()
        == QUANTITY_BELOW_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_BELOW_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_BELOW_THRESHOLD
    )
    assert (
        cart_page.get_total_cost()
        == TOTAL_COST_BELOW_SHIPMENT_THRESHOLD
    )


def test_shipment_is_free_above_threshold(
    driver: WebDriver,
    customer_data
) -> None:
    """
    Test Case 3 — Boundary value test above the shipment threshold.

    A customer sets the product quantity to a goods value slightly above
    20.00 euros. No shipment costs must be charged.
    """
    # 1. Add the shipment test product and open the cart as a logged-in customer.
    cart_page = add_shipment_product_and_open_cart(driver, customer_data)

    # 2. Increase the quantity to the value above the threshold.
    cart_page.increase_product_quantity_to(
        QUANTITY_ABOVE_SHIPMENT_THRESHOLD
    )

    # 3. Verify the product total and free shipment.
    assert (
        cart_page.get_product_quantity()
        == QUANTITY_ABOVE_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_ABOVE_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_ABOVE_THRESHOLD
    )
    assert (
        cart_page.get_total_cost()
        == TOTAL_COST_ABOVE_SHIPMENT_THRESHOLD
    )


def test_shipment_changes_from_paid_to_free(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 4 — State transition from below to above the threshold.

    A customer increases the goods value from below 20.00 euros to above
    20.00 euros. Shipment costs must change from 5.00 euros to 0.00 euros.
    """
    # 1. Add the shipment test product and open the cart as a logged-in customer.
    cart_page = add_shipment_product_and_open_cart(driver, customer_data)

    # 2. Reach the state below the threshold.
    cart_page.increase_product_quantity_to(
        QUANTITY_BELOW_SHIPMENT_THRESHOLD
    )

    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_BELOW_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_BELOW_THRESHOLD
    )

    # 3. Increase the quantity across the shipment threshold.
    cart_page.increase_product_quantity()

    # 4. Verify the transition to free shipment.
    assert (
        cart_page.get_product_quantity()
        == QUANTITY_ABOVE_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_ABOVE_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_ABOVE_THRESHOLD
    )
    assert (
        cart_page.get_total_cost()
        == TOTAL_COST_ABOVE_SHIPMENT_THRESHOLD
    )


@pytest.mark.xfail(
    reason=(
            "Known bug: Shipment cost is not recalculated after reducing the "
            "product total under the shipment cost threshold!"
    ),
    strict=True
)
def test_shipment_changes_from_free_to_paid(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 5 — State transition from above to below the threshold.

    A customer decreases the goods value from above 20.00 euros to below
    20.00 euros. Shipment costs must change from 0.00 euros to 5.00 euros.
    """
    # 1. Add the shipment test product and open the cart as a logged-in customer.
    cart_page = add_shipment_product_and_open_cart(driver, customer_data)

    # 2. Reach the state above the threshold.
    cart_page.increase_product_quantity_to(
        QUANTITY_ABOVE_SHIPMENT_THRESHOLD
    )

    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_ABOVE_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_ABOVE_THRESHOLD
    )

    # 3. Decrease the quantity below the shipment threshold.
    cart_page.decrease_product_quantity()

    # 4. Verify the transition back to paid shipment.
    assert (
        cart_page.get_product_quantity()
        == QUANTITY_BELOW_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_product_total()
        == PRODUCT_TOTAL_BELOW_SHIPMENT_THRESHOLD
    )
    assert (
        cart_page.get_shipment_cost()
        == SHIPMENT_COST_BELOW_THRESHOLD
    )
    assert (
        cart_page.get_total_cost()
        == TOTAL_COST_BELOW_SHIPMENT_THRESHOLD
    )