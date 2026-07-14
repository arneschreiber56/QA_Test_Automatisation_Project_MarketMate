"""
Testsuite for the rating feature of the MarketMate grocery store.

Verifies that the product rating feature works as expected and automates
the test cases defined in the test analysis documentation.
"""
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.home_page import HomePage
from pages.shop_page import ShopPage

from utils.constants import HOME_URL, AUTH_URL, CART_URL, SHOP_URL
from utils.test_data import (
    PRODUCT_FOR_RATING,
    VALID_STAR_RATING,
    UPDATED_STAR_RATING,
    VALID_FEEDBACK,
    UPDATED_FEEDBACK,
    MAX_LENGTH_FEEDBACK,
    TOO_LONG_FEEDBACK,
    VALID_BIRTHDATE_EXACTLY_18,
    STREET,
    CITY,
    POSTAL_CODE,
    CARD_NUMBER,
    NAME_ON_CARD,
    EXPIRATION,
    CVV
)

# Helper for avoiding code duplication when preparing purchased products.
def register_login_and_buy_product(
    driver: WebDriver,
    customer_data: dict
) -> HomePage:
    """
    Registers a new customer, logs in, purchases the rating product,
    and returns the redirected HomePage.
    """
    full_name = customer_data["full_name"]
    email = customer_data["email"]
    password = customer_data["password"]

    # Open homepage.
    home_page = HomePage(driver)
    home_page.open_url(HOME_URL)

    assert home_page.check_url(HOME_URL)

    # Open authentication page.
    auth_page = home_page.click_for_goto_auth_page()

    assert auth_page.check_url(AUTH_URL)

    # Register a new customer.
    auth_page.open_signup_form()

    assert auth_page.check_for_signup_form()

    auth_page.signup(full_name, email, password)

    assert auth_page.check_for_login_form()

    # Log in.
    home_page = auth_page.login(email, password)

    assert home_page.check_url(HOME_URL)

    # Open shop and complete age verification.
    shop_page = ShopPage(driver)
    shop_page.open_url(SHOP_URL)

    assert shop_page.check_url(SHOP_URL)

    shop_page.enter_birthdate(VALID_BIRTHDATE_EXACTLY_18)
    shop_page.confirm_birthdate()

    # Add the product to the cart.
    shop_page.add_product_to_cart(PRODUCT_FOR_RATING)

    # Open cart and confirm the correct product.
    home_page = HomePage(driver)
    cart_page = home_page.click_for_goto_cart_page()

    assert cart_page.check_url(CART_URL)
    assert cart_page.get_product_title() == PRODUCT_FOR_RATING

    # Complete the purchase.
    home_page = cart_page.complete_purchase(
        STREET,
        CITY,
        POSTAL_CODE,
        CARD_NUMBER,
        NAME_ON_CARD,
        EXPIRATION,
        CVV
    )

    assert home_page.check_url(HOME_URL)

    return home_page

# ----------------------------------------------------------------------
# Test Cases
# ----------------------------------------------------------------------

def test_rating_without_buying_product_fails(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 1 — TF5, negative path.

    A newly registered and logged-in customer opens a product that has not
    been purchased. The product page must not provide a rating form.
    """
    full_name = customer_data["full_name"]
    email = customer_data["email"]
    password = customer_data["password"]

    # 1. Open the MarketMate homepage.
    home_page = HomePage(driver)
    home_page.open_url(HOME_URL)

    assert home_page.check_url(HOME_URL)

    # 2. Navigate to the authentication page.
    auth_page = home_page.click_for_goto_auth_page()

    assert auth_page.check_url(AUTH_URL)

    # 3. Open the registration form.
    auth_page.open_signup_form()

    assert auth_page.check_for_signup_form()

    # 4. Register a new customer.
    auth_page.signup(full_name, email, password)

    assert auth_page.check_for_login_form()

    # 5. Log in with the newly registered account.
    home_page = auth_page.login(email, password)

    assert home_page.check_url(HOME_URL)

    # 6. Open the product page without buying the product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    # 7. Verify that rating is not available.
    assert not product_page.is_rating_form_visible()


def test_rating_after_logout_fails(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 2 — TF9, negative path and session management test.

    A registered customer buys a product and logs out in the same browser
    session. The logged-out customer must not be able to rate the purchased
    product.
    """
    # 1. Register, log in, and purchase the product.
    home_page = register_login_and_buy_product(
        driver,
        customer_data
    )

    # 2. Open the authentication page while still logged in.
    auth_page = home_page.click_for_goto_auth_page()

    assert auth_page.is_logout_button_visible()

    # 3. Log out in the same browser session.
    auth_page = auth_page.logout()

    assert auth_page.check_for_login_form()

    # 4. Return to the homepage without logging in again.
    auth_page.open_url(HOME_URL)
    home_page = HomePage(driver)

    assert home_page.check_url(HOME_URL)

    # 5. Open the previously purchased product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    # 6. Verify that the logged-out customer cannot rate the product.
    assert not product_page.is_rating_form_visible()


@pytest.mark.xfail(
    reason=(
            "Known bug: submitted feedback text is not displayed after submission!"
    ),
    strict=True
)
def test_customer_can_create_rating(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 3 — TF3, green path.

    A logged-in customer who has purchased the product submits an initial
    star rating and text feedback.
    """
    full_name = customer_data["full_name"]

    # 1. Register, log in, and purchase the product.
    home_page = register_login_and_buy_product(
        driver,
        customer_data
    )

    # 2. Open the purchased product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    assert product_page.get_product_name() == PRODUCT_FOR_RATING
    assert product_page.is_rating_form_visible()

    # 3. Submit the initial rating.
    product_page.submit_rating(
        VALID_STAR_RATING,
        VALID_FEEDBACK
    )

    # 4. Verify that the rating was saved.
    assert product_page.is_feedback_visible(VALID_FEEDBACK)
    assert (
        product_page.get_customer_rating(full_name)
        == VALID_STAR_RATING
    )


@pytest.mark.xfail(
    reason=(
            "Known bug: submitted feedback text is not displayed after submission!"
    ),
    strict=True
)
def test_customer_can_edit_existing_rating(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 4 — TF1, happy path.

    A customer creates a product rating and then edits both the star rating
    and the text feedback.
    """
    full_name = customer_data["full_name"]

    # 1. Register, log in, and purchase the product.
    home_page = register_login_and_buy_product(
        driver,
        customer_data
    )

    # 2. Open the purchased product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    assert product_page.is_rating_form_visible()

    # 3. Submit the initial rating.
    product_page.submit_rating(
        VALID_STAR_RATING,
        VALID_FEEDBACK
    )

    assert product_page.is_feedback_visible(VALID_FEEDBACK)
    assert (
        product_page.get_customer_rating(full_name)
        == VALID_STAR_RATING
    )

    # 4. Edit the existing rating and feedback.
    product_page.submit_rating(
        UPDATED_STAR_RATING,
        UPDATED_FEEDBACK
    )

    # 5. Verify that the edited rating was saved.
    assert product_page.is_feedback_visible(UPDATED_FEEDBACK)
    assert (
        product_page.get_customer_rating(full_name)
        == UPDATED_STAR_RATING
    )


def test_feedback_longer_than_500_characters_is_prevented(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 6 — TF2, negative boundary value test.

    A customer enters 501 feedback characters. The text field must prevent
    input beyond the maximum length of 500 characters.
    """
    # 1. Register, log in, and purchase the product.
    home_page = register_login_and_buy_product(
        driver,
        customer_data
    )

    # 2. Open the purchased product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    assert product_page.is_rating_form_visible()

    # 3. Attempt to enter 501 characters.
    product_page.enter_feedback(TOO_LONG_FEEDBACK)

    actual_feedback = product_page.get_feedback_content()

    # 4. Verify that the text field accepts no more than 500 characters.
    assert len(actual_feedback) == 500
    assert actual_feedback == TOO_LONG_FEEDBACK[:500]
    assert product_page.get_char_counter_text() == "500/500"


@pytest.mark.xfail(
    reason=(
            "Known bug: submitted feedback text is not displayed after submission!"
    ),
    strict=True
)
def test_feedback_with_exactly_500_characters_is_accepted(
    driver: WebDriver,
    customer_data: dict
) -> None:
    """
    Test Case 7 — TF2, positive boundary value test.

    A customer submits feedback containing exactly 500 characters.
    The feedback must be accepted and saved.
    """
    full_name = customer_data["full_name"]

    # 1. Register, log in, and purchase the product.
    home_page = register_login_and_buy_product(
        driver,
        customer_data
    )

    # 2. Open the purchased product.
    product_page = home_page.enter_search_term_and_select(
        PRODUCT_FOR_RATING
    )

    assert product_page.is_rating_form_visible()

    # 3. Enter exactly 500 characters.
    product_page.enter_feedback(MAX_LENGTH_FEEDBACK)

    assert len(product_page.get_feedback_content()) == 500
    assert product_page.get_char_counter_text() == "500/500"

    # 4. Select a star rating and submit the feedback.
    product_page.give_star_rating(VALID_STAR_RATING)
    product_page.send_rating()

    # 5. Verify that the boundary value was accepted and saved.
    assert product_page.is_feedback_visible(MAX_LENGTH_FEEDBACK)
    assert (
        product_page.get_customer_rating(full_name)
        == VALID_STAR_RATING
    )