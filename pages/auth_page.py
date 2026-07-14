from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class AuthPage(BasePage):
    #Locators:
    EMAIL_FIELD_LOCATOR = (
        By.XPATH, "//input[@type='email' and @placeholder='Email address']"
    )
    PASSWORD_FIELD_LOCATOR = (
        By.XPATH, "//input[@type='password' and @placeholder='Password']"
    )
    SIGN_IN_BUTTON_LOCATOR = (
        By.XPATH, "//button[@type='submit' and text()='Sign In']"
    )
    CREATE_NEW_ACCOUNT_LINK_LOCATOR = (
        By.XPATH, "//a[@class='switch-link' and contains(text(), 'Create')]"
    )
    SIGN_UP_BUTTON_LOCATOR = (
        By.XPATH, "//button[@type='submit' and text()='Sign Up']"
    )
    FULL_NAME_FIELD_SIGNUP_LOCATOR = (
        By.XPATH, "//input[@type='text' and @placeholder='Full Name']"
    )
    LOGIN_LINK_LOCATOR = (
        By.XPATH, "//a[@class='switch-link' and contains(text(), 'Login')]"
    )
    LOGOUT_BUTTON_LOCATOR = (
        By.XPATH, "//button[@class='logout-btn' and text()='Logout']"
    )

    #Functionality:
    def __init__(self, driver: WebDriver) -> None:
        """
        Initializes the authentication page.
        """
        super().__init__(driver)


    def open_signup_form(self) -> None:
        """
        Opens the customer registration form.
        """
        self.click(self.CREATE_NEW_ACCOUNT_LINK_LOCATOR)


    def signup(self, full_name: str, email: str, password: str) -> None:
        """
        Registers a new customer account.
        """
        self.type_text(self.FULL_NAME_FIELD_SIGNUP_LOCATOR, full_name)
        self.type_text(self.EMAIL_FIELD_LOCATOR, email)
        self.type_text(self.PASSWORD_FIELD_LOCATOR, password)
        self.click(self.SIGN_UP_BUTTON_LOCATOR)

    def login(self, email: str, password: str) -> "HomePage":
        """
        Logs in with the given customer credentials and returns the HomePage.
        """
        from pages.home_page import HomePage
        from utils.constants import HOME_URL

        self.type_text(self.EMAIL_FIELD_LOCATOR, email)
        self.type_text(self.PASSWORD_FIELD_LOCATOR, password)
        self.click(self.SIGN_IN_BUTTON_LOCATOR)
        self.wait_for_url(HOME_URL)

        return HomePage(self.driver)


    def check_for_signup_form(self) -> bool:
        """
        Returns whether the sign-up form is displayed.
        """
        return self.is_visible(self.FULL_NAME_FIELD_SIGNUP_LOCATOR)


    def logout(self) -> "AuthPage":
        """
        Logs the current customer out and returns the Login form.
        """
        self.click(self.LOGOUT_BUTTON_LOCATOR)
        return self


    def is_logout_button_visible(self) -> bool:
        """
        Returns whether the logout button is visible.
        """
        return self.is_visible(self.LOGOUT_BUTTON_LOCATOR)


    def check_for_login_form(self) -> bool:
        """
        Returns whether the login form is displayed.
        """
        return self.is_visible(self.SIGN_IN_BUTTON_LOCATOR)

