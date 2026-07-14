"""Provides constant parameters for running pytest testing code in this package"""

DEFAULT_TIMEOUT = 5

BASE_URL = "https://grocerymate.masterschool.com"
HOME_URL = f"{BASE_URL}/"
SHOP_URL = f"{BASE_URL}/store"
AUTH_URL = f"{BASE_URL}/auth"
CART_URL = f"{BASE_URL}/checkout"
CORONA_URL = f"{BASE_URL}/product/66b3a57b3fd5048eacb47a80"

SHIPPING_THRESHOLD = 20.00
SHIPPING_COST_BELOW_THRESHOLD = 5.00
SHIPPING_COST_ABOVE_THRESHOLD = 0.00