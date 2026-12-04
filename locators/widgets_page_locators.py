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
