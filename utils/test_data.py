"""Provides mock data for pytest tests."""
from decimal import Decimal

from utils.helpers import (
    generate_birthdate_for_age,
    generate_current_date_for_birthdate,
    generate_user_email_for_login,
    generate_randomized_full_name
)


# ----------------------------------------------------------------------
# User data
# ----------------------------------------------------------------------

BASE_USERNAME = "customer_tester"
BASE_EMAIL_DOMAIN = "@testautomation.com"

FULL_NAME = "Gus Customer"
PSWD = "Customer123"

# ----------------------------------------------------------------------
# Rating feature
# ----------------------------------------------------------------------

PRODUCT_FOR_RATING = "Celery"

VALID_STAR_RATING = 5
UPDATED_STAR_RATING = 4

VALID_FEEDBACK = "Excellent quality!"
UPDATED_FEEDBACK = "Updated feedback after editing the product rating."
EMPTY_FEEDBACK = ""
MAX_LENGTH_FEEDBACK = "A" * 500
TOO_LONG_FEEDBACK = "A" * 501

# ----------------------------------------------------------------------
# Checkout data
# ----------------------------------------------------------------------

STREET = "Zum Glücklichen Gustav 7"
CITY = "Entenhausen"
POSTAL_CODE = "12345"

CARD_NUMBER = "1111111111111111"
NAME_ON_CARD = FULL_NAME
EXPIRATION = "12/2030"
CVV = "123"

# ----------------------------------------------------------------------
# Age verification
# ----------------------------------------------------------------------

VALID_BIRTHDATE_18_PLUS_1_DAY = generate_birthdate_for_age(18, 1)
VALID_BIRTHDATE_EXACTLY_18 = generate_birthdate_for_age(18)
UNDERAGE_BIRTHDATE = generate_birthdate_for_age(17)

FUTURE_BIRTHDATE = "30-06-2030"
INVALID_US_BIRTHDATE = "01-30-2000"
INVALID_CHARACTERS_BIRTHDATE = "DD-MM-YYYY"
INVALID_LENGTH_BIRTHDATE = "011-01-2000"

EMPTY_BIRTHDATE = ""
CURRENT_DATE_FOR_BIRTHDATE = generate_current_date_for_birthdate()

# ----------------------------------------------------------------------
# Shipment cost calculation
# ----------------------------------------------------------------------

PRODUCT_FOR_SHIPMENT_TEST = "Large Flat Mushrooms"

QUANTITY_BELOW_SHIPMENT_THRESHOLD = 18
QUANTITY_ABOVE_SHIPMENT_THRESHOLD = 19

PRODUCT_TOTAL_BELOW_SHIPMENT_THRESHOLD = Decimal("19.80")
PRODUCT_TOTAL_ABOVE_SHIPMENT_THRESHOLD = Decimal("20.90")

SHIPMENT_COST_BELOW_THRESHOLD = Decimal("5.00")
SHIPMENT_COST_ABOVE_THRESHOLD = Decimal("0.00")

TOTAL_COST_BELOW_SHIPMENT_THRESHOLD = Decimal("24.80")
TOTAL_COST_ABOVE_SHIPMENT_THRESHOLD = Decimal("20.90")