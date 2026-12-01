"""
Module containing locator definitions for the DemoQA Registration Form.

Provides CSS and XPath selectors for form fields, dropdown options,
interactive elements, and the registration results table.

Includes dynamically generated locators for randomly selected
gender, hobbies, state, and city options.
"""

import random

from selenium.webdriver.common.by import By


class FormPageLocators:
    """
    Locators for elements on the Form page.
    """

    # Registration Form

    FIRST_NAME = (By.CSS_SELECTOR, "input[id='firstName']")
    LAST_NAME = (By.CSS_SELECTOR, "input[id='lastName']")
    EMAIL = (By.CSS_SELECTOR, "input[id='userEmail']")
    GENDER = (By.CSS_SELECTOR, f"label[for='gender-radio-{random.randint(1, 3)}']")
    MOBILE = (By.CSS_SELECTOR, "input[id='userNumber']")
    DATE_OF_BIRTH = (By.CSS_SELECTOR, "input[id='dateOfBirthInput']")
    SUBJECTS = (By.CSS_SELECTOR, "input[id='subjectsInput']")
    HOBBIES = (By.CSS_SELECTOR, f"label[for='hobbies-checkbox-{random.randint(1, 3)}']")
    FILE_INPUT = (By.CSS_SELECTOR, "input[id='uploadPicture']")
    CURRENT_ADDRESS = (By.CSS_SELECTOR, "textarea[id='currentAddress']")
    STATE_SELECT = (By.CSS_SELECTOR, "div[id='state']")
    STATE_INPUT = (
        By.CSS_SELECTOR,
        f"div[id='react-select-3-listbox'] div[id='react-select-3-option-{random.randint(0, 3)}']",
    )
    STATE_VALUE = (By.CSS_SELECTOR, "div[id='state'] div[class*='singleValue']")
    CITY_SELECT = (By.CSS_SELECTOR, "div[id='city']")
    CITY_INPUT = (
        By.CSS_SELECTOR,
        f"div[id='react-select-4-listbox'] div[id='react-select-4-option-{random.randint(0, 1)}']",
    )
    CITY_VALUE = (By.CSS_SELECTOR, "div[id='city'] div[class*='singleValue']")

    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[id='submit']")

    # Table result

    RESULT_TABLE = (By.XPATH, "//div[@class='table-responsive']//td[2]")
