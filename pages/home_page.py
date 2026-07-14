from selenium.webdriver.common.by import By

from pages.auth_page import AuthPage
from pages.base_page import BasePage

class HomePage(BasePage):
    #Locators:
    GOTO_AUTH_LOCATOR = (
        By.XPATH, "//div[@class='headerIcon'][1]"
    )
    GOTO_HEADER_FAVORITES_LOCATOR = (
        By.XPATH, "//div[@class='headerIcon'][2]"
    )
    GOTO_CART_LOCATOR = (
        By.XPATH, "//div[@class='headerIcon'][3]"
    )
    GOTO_HOME_LOCATOR = (
        By.XPATH, "//a[contains(text(), 'Home')][1]"
    )
    GOTO_SHOP_LOCATOR = (
        By.XPATH, "//a[contains(text(), 'Shop')][1]"
    )
    GOTO_NAV_FAVORITES_LOCATOR = (
        By.XPATH, "//a[contains(text(), 'Favorites')][1]"
    )
    GOTO_CONTACT_LOCATOR = (
        By.XPATH, "//a[contains(text(), 'Contact')][1]"
    )
    GOTO_SEARCH_LOCATOR = (
        By.XPATH, "//input[@placeholder='Search Products']"
    )
    GOTO_SUGGESTION_ITEM_LOCATOR = (
        By.XPATH, "//div[@class='suggestion-item'][1]"
    )


    #Functionality:
    def __init__(self, driver):
        super().__init__(driver)


    def enter_search_term_and_select(self, product: str) -> "ProductPage":
        """
        Searches for a product and navigates directly to its product page.
        """
        from pages.product_page import ProductPage

        self.type_text(self.GOTO_SEARCH_LOCATOR, product)
        self.click(self.GOTO_SUGGESTION_ITEM_LOCATOR)
        return ProductPage(self.driver)


    def click_for_goto_auth_page(self) -> AuthPage:
        self.click(self.GOTO_AUTH_LOCATOR)
        return AuthPage(self.driver)


    def click_for_goto_cart_page(self) -> "CartPage":
        """
        Opens the shopping cart and returns the cart page.
        """
        from pages.cart_page import CartPage
        from utils.constants import CART_URL

        self.click(self.GOTO_CART_LOCATOR)
        self.wait_for_url(CART_URL)

        return CartPage(self.driver)


    def check_url(self, url: str):
        return self.wait_for_url(url)
