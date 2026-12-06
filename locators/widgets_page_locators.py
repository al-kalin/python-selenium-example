from selenium.webdriver.common.by import By


class AccordianPageLocators:
    """
    Locators for elements on the Accordian page.
    """

    SECTION_FIRST = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(1) button",
    )
    SECTION_CONTENT_FIRST = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(1) p",
    )
    SECTION_SECOND = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(2) button",
    )
    SECTION_CONTENT_SECOND = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(2) p",
    )
    SECTION_THIRD = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(3) button",
    )
    SECTION_CONTENT_THIRD = (
        By.CSS_SELECTOR,
        "div[class='accordion-item']:nth-of-type(3) p",
    )


class AutoCompletePageLocators:
    """
    Locators for elements on the Auto Complete page.
    """
    # multiple

    MULTIPLE_INPUT = (By.CSS_SELECTOR, "input[id='autoCompleteMultipleInput']")
    MULTIPLE_VALUE = (
        By.CSS_SELECTOR,
        "div[class*='auto-complete__multi-value__label']",
    )
    MULTIPLE_VALUE_REMOVE = (
        By.CSS_SELECTOR,
        "div[class*='auto-complete__multi-value__remove'] svg path",
    )
    MULTIPLE_VALUE_REMOVE_ALL = (
        By.CSS_SELECTOR,
        "div[class*='auto-complete__clear-indicator'] svg path",
    )

    # single

    SINGLE_INPUT = (By.CSS_SELECTOR, "input[id='autoCompleteSingleInput']")
    SINGLE_VALUE = (By.CSS_SELECTOR, "div[class*='auto-complete__single-value']")
