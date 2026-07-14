from utils.constants import DEFAULT_TIMEOUT
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.expected_conditions import \
    presence_of_all_elements_located
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# noinspection PyTypeChecker
class BasePage:
    def __init__(self, driver: WebDriver) -> None:
        """
        Initializes the page object with the Selenium WebDriver instance.
        """
        self.driver = driver
        self.timeout = DEFAULT_TIMEOUT


    def open_url(self, url: str) -> None:
        """
        Opens the given URL in the current browser window.
        """
        self.driver.get(url)


    def find_element(self, locator: tuple) -> WebElement:
        """
        Waits until a single element is present and returns it.
        """
        return WebDriverWait(self.driver, self.timeout).until(
            EC.presence_of_element_located(locator)
        )


    def find_elements(self, locator: tuple) -> list[WebElement]:
        """
        Waits until all matching elements are present and returns them.
        """
        return WebDriverWait(self.driver, self.timeout).until(
            presence_of_all_elements_located(locator)
        )


    def click(self, locator: tuple) -> None:
        """
        Waits for an element and clicks it.
        """
        self.find_element(locator).click()


    def type_text(self, locator: tuple, text: str) -> None:
        """
        Clears an input field and enters the given text.
        """
        field = self.find_element(locator)
        field.clear()
        field.send_keys(text)


    def get_text(self, locator: tuple) -> str:
        """
        Returns the visible text of an element.
        """
        return self.find_element(locator).text


    def is_visible(self, locator: tuple) -> bool:
        """
        Returns whether an element is visible within the timeout period.
        """
        try:
            return self.find_element(locator).is_displayed()
        except TimeoutException:
            return False


    def wait_for_url(self, url: str) -> bool:
        """
        Waits until the browser reaches the expected URL.
        """
        return WebDriverWait(self.driver, self.timeout).until(
            EC.url_to_be(url)
        )


    def check_url(self, expected_url: str) -> bool:
        """
        Checks whether the current browser URL matches the expected URL.
        """
        return self.driver.current_url == expected_url