"""
This module contains locators for the Alerts, Frame and Windows pages.
"""

from selenium.webdriver.common.by import By

class BrowserWindowsPageLocators():
    """
    Locators for elements on the Browser Window page.
    """

    NEW_TAB_BUTTON = (By.CSS_SELECTOR, "button[id='tabButton']")
    NEW_WINDOW_BUTTON = (By.CSS_SELECTOR, "button[id='windowButton']")

    TITLE_NEW = (By.CSS_SELECTOR, "h1[id='sampleHeading']")
