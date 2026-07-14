# MarketMate Test Automation Project

Automated end-to-end test project for the **MarketMate Grocery Store** web application.

The project verifies selected business-critical features of the application using:

- Python
- pytest
- Selenium WebDriver
- Page Object Model
- pytest-html

The automated tests currently focus on:

1. age verification for alcoholic products,
2. product rating functionality,
3. shipment cost calculation,
4. authentication and session behavior,
5. selected checkout and cart workflows.

---

## Project Goal

The goal of this project is to automate test cases that were derived from structured test analysis.

The test design includes techniques such as:

- equivalence partitioning,
- boundary value analysis,
- decision table testing,
- state transition testing,
- positive and negative path testing.

The implementation separates test logic, page interactions, test data, and configuration to keep the project maintainable and reusable.

---

## System Under Test

MarketMate Grocery Store:

```text
https://grocerymate.masterschool.com/
```

Main application areas used by the tests:

```text
/
 /auth
 /store
 /cart
 /product/<product_id>
```

---

## Tested Features

### Age Verification

The age verification tests check whether access to alcoholic products is handled correctly.

Covered scenarios include:

- customer is under 18,
- customer is exactly 18,
- customer is older than 18,
- invalid birthdate formats,
- future birthdates,
- closing the age verification form without entering a date,
- opening alcoholic products through direct navigation.

### Product Rating

The rating tests verify whether only eligible customers can rate purchased products.

Covered scenarios include:

- rating without purchasing the product,
- rating while logged out,
- creating a rating,
- editing an existing rating,
- entering feedback with exactly 500 characters,
- attempting to enter more than 500 characters.

A known application defect currently affects the display of submitted feedback text. Tests that verify this behavior are marked with:

```python
@pytest.mark.xfail(
    reason="Known bug: submitted feedback text is not displayed!",
    strict=True
)
```

### Shipment Cost Calculation

Shipment costs depend on the total value of the products in the cart.

Expected rule:

```text
Product total below 20.00 €  ->  5.00 € shipment cost
Product total of 20.00 € or more  ->  0.00 € shipment cost
```

Covered scenarios include:

- empty cart,
- product total below the threshold,
- product total above the threshold,
- changing quantity from below to above the threshold,
- changing quantity from above to below the threshold.

---

## Project Structure

```text
QA_Project_Test_Automatization/
│
├── pages/
│   ├── auth_page.py
│   ├── base_page.py
│   ├── cart_page.py
│   ├── home_page.py
│   ├── product_page.py
│   └── shop_page.py
│
├── tests/
│   ├── conftest.py   
│   ├── test_age_verification_feature.py
│   ├── test_rating_feature.py
│   └── test_shipment_cost_calculation_feature.py
│
├── utils/
│   ├── constants.py
│   ├── utils.py
│   └── test_data.py
│
├── reports/
├── screenshots/
├── requirements.txt
└── README.md
```

---

## Page Object Model

The project uses the Page Object Model.

Each page class contains:

- element locators,
- page-specific actions,
- page-specific verification methods,
- navigation methods that return the next page object.

Example:

```python
auth_page = home_page.click_for_goto_auth_page()
home_page = auth_page.login(email, password)
cart_page = home_page.click_for_goto_cart_page()
```

This keeps Selenium details out of the test cases and makes the tests easier to read.

---

## BasePage

`BasePage` contains reusable Selenium functionality shared by all page objects.

Examples include:

```python
open_url()
find_element()
find_elements()
click()
type_text()
get_text()
is_visible()
wait_for_url()
check_url()
```

All page classes inherit from `BasePage`.

---

## Test Data

Reusable test data is stored in:

```text
utils/test_data.py
```

This includes:

- customer data,
- product names,
- birthdates,
- rating values,
- feedback text,
- shipment address,
- payment data,
- expected cart totals,
- expected shipment costs.

Unique customer identities are generated for tests that require registration.

Example:

```python
def generate_randomized_full_name(fullname: str) -> str:
    return f"{fullname}{''.join(random.choices(string.ascii_letters, k=6))}"
```

Unique email addresses are also generated so that repeated test runs do not fail because an account already exists.

---

## Requirements

Recommended environment:

```text
Python 3.12 or newer
Google Chrome
ChromeDriver compatible with the installed Chrome version
```

Install the Python dependencies with:

```bash
python -m pip install -r requirements.txt
```

Typical dependencies:

```text
selenium
pytest
pytest-html
pytest-metadata
```

---

## Running the Tests

Run the complete test suite:

```bash
python -m pytest
```

Run one test file:

```bash
python -m pytest tests/test_rating_feature.py
```

Run one specific test:

```bash
python -m pytest tests/test_rating_feature.py::test_customer_can_create_rating
```

Run tests with console output:

```bash
python -m pytest -s
```

Run tests in verbose mode:

```bash
python -m pytest -v
```

---

## HTML Reports

The project supports HTML reports through `pytest-html`.

Example:

```bash
python -m pytest path(testfile) --html="reports/report_$(date +%Y-%m-%d_%H-%M-%S).html" --self-contained-html
```

This creates a timestamped report in the `reports` directory.

Example output:

```text
reports/report_2026-07-13_22-33-22.html
```

---

## Screenshots on Test Failure

The `pytest_runtest_makereport` hook in `conftest.py` can automatically create screenshots when a Selenium test fails.

Screenshots are stored in:

```text
screenshots/
```

Typical file format:

```text
2026-07-13_22-33-22_test_customer_can_create_rating.png
```

This helps with failure analysis and provides visual evidence of the application state.

---

## Fixtures

The Selenium WebDriver is provided through a pytest fixture in `conftest.py`.

Simplified example:

```python
@pytest.fixture(scope="function")
def driver() -> WebDriver:
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(DEFAULT_TIMEOUT)

    yield driver

    driver.quit()
```

A new browser session is created for every test function.

This improves test isolation and reduces the risk that one test influences another.

Additional fixtures provide unique customer data for registration tests.

---

## Known Defects

### Submitted feedback text is not displayed

After a customer submits a rating with text feedback, the feedback text is not displayed on the product page.

Affected tests are marked as expected failures.

Expected result:

```text
The submitted feedback is visible on the product page.
```

Actual result:

```text
The star rating is submitted, but the feedback text is not visible.
```

### Shipment cost does not always update after decreasing quantity

During the transition from a product total above the free-shipment threshold to a total below the threshold, the displayed shipment cost may remain at `0.00 €`.

Expected result:

```text
Shipment cost changes from 0.00 € to 5.00 €.
```

Observed result:

```text
Shipment cost remains 0.00 € after the product total falls below 20.00 €.
```

This behavior should be confirmed through repeated execution before it is permanently documented as an application defect.

---

## Important Locator Note

Class matching with `contains()` must be used carefully.

This locator is too broad:

```python
"//div[contains(@class, 'total-container')]//h5[2]"
```

It matches both:

```text
product-total-container
total-container
```

A more precise locator is:

```python
"//div[@class='total-container']/h5[2]"
```

This ensures that the actual total value is selected.

---

## Test Design Principles

The project follows these principles:

- one WebDriver session per test,
- clear separation of test logic and Selenium logic,
- reusable helper functions for repeated workflows,
- explicit waits instead of arbitrary sleep calls,
- dynamic test data for customer registration,
- Decimal instead of float for prices,
- meaningful assertions,
- automated evidence through HTML reports and screenshots,
- known defects documented with `pytest.mark.xfail`.

---

## Price Handling

Displayed prices are converted to `Decimal` values.

Example:

```python
def convert_price_to_decimal(self, price_text: str) -> Decimal:
    normalized_price = (
        price_text
        .replace("€", "")
        .replace(",", ".")
        .strip()
    )

    return Decimal(normalized_price)
```

`Decimal` is preferred over `float` because monetary values should not be compared using binary floating-point arithmetic.

---

## Current Status

The project contains automated tests for three major MarketMate features.

Current test coverage includes:

```text
Age verification
Product rating
Shipment cost calculation
Authentication and logout behavior
Cart and checkout interactions
Boundary value tests
State transition tests
Negative path tests
```

The suite is still being expanded and refined as the application changes.

---

## Author

**Dr. Arne Schreiber**

Software QA Engineering training project  
MSIT / Masterschool
