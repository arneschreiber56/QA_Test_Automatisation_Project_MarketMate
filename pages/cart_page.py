from decimal import Decimal, InvalidOperation

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


from pages.base_page import BasePage


class CartPage(BasePage):
    # Locators:
    PRODUCT_TITLE_LOCATOR = (
        By.XPATH,
        "//h5[contains(@class, 'checkout-product-title')]"
    )
    STREET_ADDRESS_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='street']"
    )
    CITY_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='city']"
    )
    POSTAL_CODE_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='postalCode']"
    )
    CARD_NUMBER_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='cardNumber']"
    )
    NAME_ON_CARD_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='nameOnCard']"
    )
    EXPIRATION_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='expiration']"
    )
    CVV_FIELD_LOCATOR = (
        By.XPATH,
        "//input[@name='cvv']"
    )
    BUY_NOW_BUTTON_LOCATOR = (
        By.XPATH,
        "//button[text()='Buy now']"
    )
    EMPTY_CART_NOTICE_LOCATOR = (
        By.XPATH,
        "//div[contains(@class, 'empty-cart-container')]"
        "//h2[text()='Your cart is empty']"
    )
    EMPTY_CART_DESCRIPTION_LOCATOR = (
        By.XPATH,
        "//div[contains(@class, 'empty-cart-container')]"
        "//p[contains(text(), 'There are no products in your cart')]"
    )
    SHIPMENT_COST_LOCATOR = (
        By.XPATH,
        "//div[@class='shipment-container']/h5[2]"
    )
    PRODUCT_TOTAL_LOCATOR = (
        By.XPATH,
        "//div[@class='product-total-container']/h5[2]"
    )
    TOTAL_COST_LOCATOR = (
        By.XPATH,
        "//div[@class='total-container']/h5[2]"
    )
    QUANTITY_INPUT_LOCATOR = (
        By.XPATH,
        "//input[contains(@class, 'quantity-input')]"
    )
    INCREASE_QUANTITY_BUTTON_LOCATOR = (
        By.XPATH,
        "//button[contains(@class, 'plus')]"
    )
    DECREASE_QUANTITY_BUTTON_LOCATOR = (
        By.XPATH,
        "//button[contains(@class, 'minus')]"
    )
    REMOVE_PRODUCT_BUTTON_LOCATOR = (
        By.XPATH,
        "//a[contains(@class, 'remove-icon')]"
    )

    # Functionality:
    def __init__(self, driver: WebDriver) -> None:
        """
        Initializes the cart page.
        """
        super().__init__(driver)


    def get_product_title(self) -> str:
        """
        Returns the displayed product title.
        """
        return self.get_text(self.PRODUCT_TITLE_LOCATOR)


    def fill_shipment_address(
        self,
        street: str,
        city: str,
        postal_code: str
    ) -> None:
        """
        Fills in the shipment address required for the checkout process.
        """
        self.type_text(self.STREET_ADDRESS_FIELD_LOCATOR, street)
        self.type_text(self.CITY_FIELD_LOCATOR, city)
        self.type_text(self.POSTAL_CODE_FIELD_LOCATOR, postal_code)


    def fill_payment_details(
        self,
        card_number: str,
        name_on_card: str,
        expiration: str,
        cvv: str
    ) -> None:
        """
        Fills in the payment information required to complete a purchase.
        """
        self.type_text(self.CARD_NUMBER_FIELD_LOCATOR, card_number)
        self.type_text(self.NAME_ON_CARD_FIELD_LOCATOR, name_on_card)
        self.type_text(self.EXPIRATION_FIELD_LOCATOR, expiration)
        self.type_text(self.CVV_FIELD_LOCATOR, cvv)


    def buy_now(self) -> "HomePage":
        """
        Completes the purchase and returns the redirected HomePage.
        """
        from pages.home_page import HomePage

        self.click(self.BUY_NOW_BUTTON_LOCATOR)
        return HomePage(self.driver)


    def complete_purchase(
        self,
        street: str,
        city: str,
        postal_code: str,
        card_number: str,
        name_on_card: str,
        expiration: str,
        cvv: str
    ) -> "HomePage":
        """
        Completes the checkout process by entering the shipment address,
        entering the payment details, and submitting the purchase.
        Returns the redirected HomePage.
        """
        self.fill_shipment_address(street, city, postal_code)
        self.fill_payment_details(
            card_number,
            name_on_card,
            expiration,
            cvv
        )
        return self.buy_now()


    def is_empty_cart_notice_visible(self) -> bool:
        """
        Returns whether the empty-cart notification is displayed.
        """
        return self.is_visible(self.EMPTY_CART_NOTICE_LOCATOR)


    def is_empty_cart_description_visible(self) -> bool:
        """
        Returns whether the empty-cart description is displayed.
        """
        return self.is_visible(self.EMPTY_CART_DESCRIPTION_LOCATOR)


    def is_shipment_cost_visible(self) -> bool:
        """
        Returns whether shipment costs are displayed.
        """
        return self.is_visible(self.SHIPMENT_COST_LOCATOR)


    def convert_price_to_decimal(self, price_text: str) -> Decimal:
        """
        Converts a displayed euro price into a Decimal value.

        Euro symbols and spaces are removed, while decimal commas are
        converted into decimal points.
        """
        normalized_price = (
            price_text
            .replace("€", "")
            .replace(",", ".")
            .strip()
        )

        try:
            return Decimal(normalized_price)
        except InvalidOperation as error:
            raise ValueError(
                f"Could not convert price '{price_text}' into a number."
            ) from error


    def get_shipment_cost(self) -> Decimal:
        """
        Returns the displayed shipment cost as a Decimal value.
        """
        shipment_cost_text = self.get_text(
            self.SHIPMENT_COST_LOCATOR
        )
        return self.convert_price_to_decimal(shipment_cost_text)


    def get_product_total(self) -> Decimal:
        """
        Returns the displayed total value of all products as a Decimal value.
        """
        product_total_text = self.get_text(
            self.PRODUCT_TOTAL_LOCATOR
        )
        return self.convert_price_to_decimal(product_total_text)


    def get_total_cost(self) -> Decimal:
        """
        Returns the displayed total cost including shipment as a Decimal value.
        """
        total_cost_text = self.get_text(
            self.TOTAL_COST_LOCATOR
        )
        return self.convert_price_to_decimal(total_cost_text)


    def get_product_quantity(self) -> int:
        """
        Returns the currently selected product quantity.
        """
        quantity_field = self.find_element(
            self.QUANTITY_INPUT_LOCATOR
        )
        quantity_value = quantity_field.get_attribute("value")

        if quantity_value is None:
            raise ValueError(
                "The product quantity field does not contain a value."
            )

        return int(quantity_value)


    def increase_product_quantity(self) -> None:
        """
        Increases the product quantity by one and waits until the updated
        quantity is displayed.
        """
        previous_quantity = self.get_product_quantity()

        self.click(self.INCREASE_QUANTITY_BUTTON_LOCATOR)

        WebDriverWait(self.driver, self.timeout).until(
            lambda _: (
                self.get_product_quantity()
                == previous_quantity + 1
            )
        )


    def decrease_product_quantity(self) -> None:
        """
        Decreases the product quantity by one and waits until the updated
        quantity is displayed.
        """
        previous_quantity = self.get_product_quantity()

        if previous_quantity <= 1:
            raise ValueError(
                "The product quantity cannot be decreased below one."
            )

        self.click(self.DECREASE_QUANTITY_BUTTON_LOCATOR)

        WebDriverWait(self.driver, self.timeout).until(
            lambda _: (
                self.get_product_quantity()
                == previous_quantity - 1
            )
        )


    def increase_product_quantity_to(
        self,
        target_quantity: int
    ) -> None:
        """
        Increases the product quantity until the specified target quantity
        has been reached.
        """
        if target_quantity < 1:
            raise ValueError(
                "The target quantity must be at least one."
            )

        current_quantity = self.get_product_quantity()

        if target_quantity < current_quantity:
            raise ValueError(
                "The target quantity is lower than the current quantity."
            )

        while self.get_product_quantity() < target_quantity:
            self.increase_product_quantity()


    def decrease_product_quantity_to(
        self,
        target_quantity: int
    ) -> None:
        """
        Decreases the product quantity until the specified target quantity
        has been reached.
        """
        if target_quantity < 1:
            raise ValueError(
                "The target quantity must be at least one."
            )

        current_quantity = self.get_product_quantity()

        if target_quantity > current_quantity:
            raise ValueError(
                "The target quantity is higher than the current quantity."
            )

        while self.get_product_quantity() > target_quantity:
            self.decrease_product_quantity()


    def remove_product(self) -> None:
        """
        Removes the product from the cart and waits until the empty-cart
        notification is displayed.
        """
        self.click(self.REMOVE_PRODUCT_BUTTON_LOCATOR)

        WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(
                self.EMPTY_CART_NOTICE_LOCATOR
            )
        )

