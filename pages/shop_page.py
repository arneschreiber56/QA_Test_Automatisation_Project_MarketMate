from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage

class ShopPage(BasePage):
    #Locators:
    AGE_VERIFICATION_MASK_LOCATOR = (
        By.XPATH, "//h2[text()='Age Verification']"
    )
    BIRTHDATE_FIELD_LOCATOR = (
        By.XPATH, "//input[@type='text' and @placeholder='DD-MM-YYYY']"
    )
    BIRTHDATE_CONFIRM_BUTTON_LOCATOR = (
        By.XPATH, "//button[text()='Confirm']"
    )
    ALCOHOL_NAV_LINK_LOCATOR = (
        By.XPATH, "//a[text()='Alocohol']"
    )
    UNDERAGE_NOTICE_LOCATOR = (
        By.XPATH, "//h2[text()='Underage Notice']"
    )
    ALCOHOL_PRODUCT_CIDER_LOCATOR = (
        By.XPATH, "//p[contains(text(), 'Cider')]"
    )
    CELERY_PRODUCT_CARD_LOCATOR = (
        By.XPATH, "//div[contains(@class, 'product-card')][.//p[text()='Celery']]"
    )
    CELERY_ADD_TO_CART_BUTTON_LOCATOR = (
        By.XPATH,
        "//div[contains(@class, 'product-card')][.//p[text()='Celery']]//button[contains(text(), 'Add to Cart')]"
    )
    CELERY_PRODUCT_NAME_LOCATOR = (
        By.XPATH, "//p[text()='Celery']"
    )
    GOTO_CART_LOCATOR = (
        By.XPATH, "//div[@class='headerIcon'][3]"
    )
    NEXT_PAGE_BUTTON_LOCATOR = (
        By.XPATH,
        "//button[contains(@class, 'pagination-link') and text()='Next']"
    )
    ACTIVE_PAGE_LOCATOR = (
        By.XPATH,
        "//li[contains(@class, 'pagination-item') "
        "and contains(@class, 'active')]"
        "//button[contains(@class, 'pagination-link')]"
    )

    # Functionality:
    def __init__(self, driver) -> None:
        super().__init__(driver)


    def is_age_verification_displayed(self) -> bool:
        return self.is_visible(self.AGE_VERIFICATION_MASK_LOCATOR)


    def enter_birthdate(self, birthdate: str) -> None:
        self.type_text(self.BIRTHDATE_FIELD_LOCATOR, birthdate)


    def confirm_birthdate(self) -> None:
        self.click(self.BIRTHDATE_CONFIRM_BUTTON_LOCATOR)


    def open_alcohol_category(self) -> None:
        self.click(self.ALCOHOL_NAV_LINK_LOCATOR)


    def add_celery_to_cart(self) -> None:
        self.click(self.CELERY_ADD_TO_CART_BUTTON_LOCATOR)


    def open_celery_product(self) -> "ProductPage":
        from pages.product_page import ProductPage

        self.click(self.CELERY_PRODUCT_NAME_LOCATOR)
        return ProductPage(self.driver)


    def go_to_cart(self) -> "CartPage":
        from pages.cart_page import CartPage

        self.click(self.GOTO_CART_LOCATOR)
        return CartPage(self.driver)


    def get_product_card_locator(self, product_name: str) -> tuple:
        """
        Returns the locator for the product card with the specified name.
        """
        return (
            By.XPATH,
            "//div[contains(@class, 'product-card')]"
            f"[.//p[@class='lead' and normalize-space()='{product_name}']]"
        )


    def get_add_to_cart_button_locator(self, product_name: str) -> tuple:
        """
        Returns the Add to Cart button locator for the specified product.
        """
        return (
            By.XPATH,
            "//div[contains(@class, 'product-card')]"
            f"[.//p[@class='lead' and normalize-space()='{product_name}']]"
            "//button[contains(@class, 'btn-cart')]"
        )


    def add_product_to_cart(self, product_name: str) -> None:
        """
        Searches the paginated product list and adds the specified product
        to the cart.
        """
        product_locator = self.get_product_card_locator(product_name)

        while True:
            product_elements = self.driver.find_elements(*product_locator)

            if product_elements:
                self.click(
                    self.get_add_to_cart_button_locator(product_name)
                )
                return

            next_button = self.find_element(
                self.NEXT_PAGE_BUTTON_LOCATOR
            )

            if not next_button.is_enabled():
                raise ValueError(
                    f"Product '{product_name}' was not found in the shop."
                )

            current_page_number = self.get_text(
                self.ACTIVE_PAGE_LOCATOR
            )

            next_button.click()

            WebDriverWait(self.driver, self.timeout).until(
                lambda _: self.get_text(
                    self.ACTIVE_PAGE_LOCATOR
                ) != current_page_number
            )