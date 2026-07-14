from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    # Locators:
    PRODUCT_NAME_LOCATOR = (
        By.XPATH, "//section[contains(@class, 'productDetailContainer')]//h2"
    )
    ADD_COMMENT_TITLE_LOCATOR = (
        By.XPATH, "//h5[text()='Add a comment']"
    )
    INTERACTIVE_STAR_LOCATOR = (
        By.XPATH,
        "//div[contains(@class, 'interactive-rating')]//span[contains(@class, 'star')]"
    )
    FEEDBACK_TEXTFIELD_LOCATOR = (
        By.XPATH, "//textarea[@placeholder='What is your view?']"
    )
    CHAR_COUNTER_LOCATOR = (
        By.XPATH, "//div[contains(@class, 'new-review-char-counter')]//span"
    )
    SEND_REVIEW_BUTTON_LOCATOR = (
        By.XPATH, "//button[contains(@class, 'new-review-btn-send')]"
    )
    CANCEL_REVIEW_BUTTON_LOCATOR = (
        By.XPATH, "//button[contains(@class, 'new-review-btn-cancel')]"
    )

    # Functionality:
    def __init__(self, driver) -> None:
        super().__init__(driver)


    def get_product_name(self) -> str:
        return self.get_text(self.PRODUCT_NAME_LOCATOR)


    def is_rating_form_visible(self) -> bool:
        return self.is_visible(self.ADD_COMMENT_TITLE_LOCATOR)


    def give_star_rating(self, stars: int) -> None:
        """
        Validates the requested star rating and clicks the corresponding
        interactive rating star.
        """
        if not 1 <= stars <= 5:
            raise ValueError("Star rating must be between 1 and 5.")
        star_elements = self.find_elements(self.INTERACTIVE_STAR_LOCATOR)
        star_elements[stars - 1].click()


    def enter_feedback(self, feedback: str) -> None:
        self.type_text(self.FEEDBACK_TEXTFIELD_LOCATOR, feedback)


    def get_feedback_content(self) -> str:
        """
        Returns the current content of the feedback text field.
        """
        content = self.find_element(self.FEEDBACK_TEXTFIELD_LOCATOR
                                    ).get_attribute("value")
        return content or ""


    def is_feedback_visible(self, feedback: str) -> bool:
        """
        Returns wether the specified feedback is displayed in the comments.
        """
        feedback_locator = (
            By.XPATH,
            f"//section[contains(@class, 'product-comments')]"
            f"//p[normalize-space()='{feedback}']"
        )

        return self.is_visible(feedback_locator)


    def get_char_counter_text(self) -> str:
        return self.get_text(self.CHAR_COUNTER_LOCATOR)


    def send_rating(self) -> None:
        self.click(self.SEND_REVIEW_BUTTON_LOCATOR)


    def submit_rating(self, stars: int, feedback: str) -> None:
        """
        Submits a product rating with the specified star rating and feedback.
        """
        self.give_star_rating(stars)
        self.enter_feedback(feedback)
        self.send_rating()


    def get_customer_rating(self, customer_name: str) -> int:
        """
        Returns the number of full stars displayed for the specified customer.
        """
        full_star_locator = (
            By.XPATH,
            "//div[contains(concat(' ', normalize-space(@class), ' '), "
            "' comment ')]"
            f"[.//strong[normalize-space()='{customer_name}']]"
            "//div[contains(concat(' ', normalize-space(@class), ' '), "
            "' rating ')]"
            "//span[contains(concat(' ', normalize-space(@class), ' '), "
            "' star ') and "
            "contains(concat(' ', normalize-space(@class), ' '), ' full ')]"
        )

        return len(self.find_elements(full_star_locator))
