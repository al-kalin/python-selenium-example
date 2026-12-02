import random
import time
from lorem_text import lorem

from locators.alerts_frame_windows_page_locators import (
    AlertsPageLocators,
    BrowserWindowsPageLocators,
)
from pages.base_page import BasePage


class BrowserWindowsPage(BasePage):
    """
    Page Object class for the Browser Windows page.

    Provides methods for interacting with the different buttons.
    """

    locators = BrowserWindowsPageLocators()

    def check_opened(self, button):
        """
        Opens a new browser tab or window and retrieves its heading text.

        Args:
            button (str): Type of browser element to open.
                Accepted values are 'new_tab' and 'new_window'.

        Returns:
            str: Heading text displayed on the newly opened page.

        Raises:
            ValueError: If an unknown button type is provided.
        """

        if button == "new_tab":
            self.element_is_visible(self.locators.NEW_TAB_BUTTON).click()
        elif button == "new_window":
            self.element_is_visible(self.locators.NEW_WINDOW_BUTTON).click()
        else:
            raise ValueError(f"Unknown button type: {button}")
        self.switch_to_new_tab(1)
        text_title = self.element_is_present(self.locators.TITLE_NEW).text
        return text_title


class AlertsPage(BasePage):
    """
    Page object for the Alerts page.

    Inherits common browser interaction methods from BasePage.
    Provides functionality for handling JavaScript alerts and prompt boxes.
    """

    locators = AlertsPageLocators()

    def check_see_alert(self):
        """
        Opens a simple JavaScript alert and retrieves its text.

        Returns:
            str: Text displayed in the alert window.
        """

        self.element_is_visible(self.locators.SEE_ALERT_BUTTON).click()
        alert_window = self.driver.switch_to.alert
        return alert_window.text

    def check_alert_appear_5_sec(self):
        """
        Opens an alert that appears after a five-second delay.

        Waits for the alert to appear and retrieves its text.

        Returns:
            str: Text displayed in the alert window.
        """

        self.element_is_visible(self.locators.APPEAR_ALERT_AFTER_5_SEC_BUTTON).click()
        time.sleep(6)
        alert_window = self.driver.switch_to.alert
        return alert_window.text

    def check_confirm_box_alert(self):
        """
        Opens a confirmation alert and randomly accepts or dismisses it.

        Returns:
            tuple: A tuple containing:
                - str: Result text displayed on the page.
                - str: Action performed ('Ok' or 'Cancel').
        """

        self.element_is_visible(self.locators.CONFIRM_BOX_ALERT_BUTTON).click()
        alert_window = self.driver.switch_to.alert
        actions = {"Ok": alert_window.accept, "Cancel": alert_window.dismiss}
        action = random.choice(list(actions.keys()))
        actions[action]()
        text_result = self.element_is_present(
            self.locators.CONFIRM_BOX_ALERT_RESULT
        ).text
        return text_result, action

    def check_prompt_box_alert(self):
        """
        Opens a prompt alert, enters randomly generated text, and accepts it.

        Generates five random words, enters them into the prompt alert,
        and retrieves the resulting text displayed on the page.

        Returns:
            tuple: A tuple containing:
                - str: Text entered into the prompt alert.
                - str: Result text displayed on the page.
        """

        text = lorem.words(5)
        self.element_is_visible(self.locators.PROMPT_BOX_ALERT_BUTTON).click()
        alert_window = self.driver.switch_to.alert
        alert_window.send_keys(text)
        alert_window.accept()
        text_result = self.element_is_present(
            self.locators.PROMPT_BOX_ALERT_RESULT
        ).text
        return text, text_result
