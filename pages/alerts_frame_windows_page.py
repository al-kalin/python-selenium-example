import random
import time
from lorem_text import lorem

from locators.alerts_frame_windows_page_locators import (
    AlertsPageLocators,
    BrowserWindowsPageLocators,
    FramesPageLocators,
    ModalDialogsPageLocators,
    NestedFramesPageLocators,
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


class FramesPage(BasePage):
    """
    Page object for the Frames page.

    Inherits common browser interaction methods from BasePage.
    Provides functionality for accessing and verifying frame content.
    """

    locators = FramesPageLocators()

    def check_frame(self, frame_num):
        """
        Switches to the specified frame and retrieves its content and dimensions.

        Gets the frame's width and height, switches into the frame,
        retrieves the heading text, and switches back to the default content.

        Args:
            frame_num (str): Frame identifier. Accepted values are
                'frame1' and 'frame2'.

        Returns:
            list: A list containing:
                - str: Heading text displayed inside the frame.
                - str: Frame width.
                - str: Frame height.
        """

        if frame_num == "frame1":
            frame = self.element_is_present(self.locators.FIRST_FRAME)
            width = frame.get_attribute("width")
            height = frame.get_attribute("height")
            try:
                self.driver.switch_to.frame(frame)
                text = self.element_is_present(self.locators.TITLE_FRAME).text
            finally:
                self.driver.switch_to.default_content()
            return [text, width, height]
        if frame_num == "frame2":
            frame = self.element_is_present(self.locators.SECOND_FRAME)
            width = frame.get_attribute("width")
            height = frame.get_attribute("height")
            try:
                self.driver.switch_to.frame(frame)
                text = self.element_is_present(self.locators.TITLE_FRAME).text
            finally:
                self.driver.switch_to.default_content()
            return [text, width, height]


class NestedFramesPage(BasePage):
    """
    Page object for the Nested Frames page.

    Inherits common browser interaction methods from BasePage.
    Provides functionality for accessing and verifying nested frame content.
    """

    locators = NestedFramesPageLocators()

    def check_nested_frames(self):
        """
        Switches between nested frames and retrieves their displayed text.

        First, switches to the parent frame and retrieves its text.
        Then, switches to the child frame nested inside the parent frame
        and retrieves its text.

        Returns:
            tuple: A tuple containing:
                - str: Text displayed in the parent frame.
                - str: Text displayed in the child frame.
        """

        parent_frame = self.element_is_present(self.locators.PARENT_FRAME)
        self.driver.switch_to.frame(parent_frame)
        parent_text = self.element_is_present(self.locators.PARENT_FRAME_TEXT).text
        child_frame = self.element_is_present(self.locators.CHILD_FRAME)
        self.driver.switch_to.frame(child_frame)
        child_text = self.element_is_present(self.locators.CHILD_FRAME_TEXT).text
        return parent_text, child_text


class ModalDialogsPage(BasePage):
    """
    Page object for the Modal Dialogs page.

    Inherits common browser interaction methods from BasePage.
    Provides functionality for opening and verifying modal dialogs.
    """

    locators = ModalDialogsPageLocators()

    def check_modal_dialog(self):
        """
        Opens small and large modal dialogs and retrieves their information.

        Opens the small modal, retrieves its title and body text length,
        and closes it. Then opens the large modal and retrieves its title
        and body text length.

        Returns:
            tuple: A tuple containing two lists:
                - list: Small modal title and body text length.
                - list: Large modal title and body text length.
        """

        self.element_is_visible(self.locators.SMALL_MODAL_BUTTON).click()
        title_small = self.element_is_visible(self.locators.SMALL_MODAL_TITLE).text
        body_small_text = self.element_is_visible(self.locators.SMALL_MODAL_BODY).text
        self.element_is_visible(self.locators.SMALL_MODAL_CLOSE_BUTTON).click()
        self.element_is_visible(self.locators.LARGE_MODAL_BUTTON).click()
        title_large = self.element_is_visible(self.locators.LARGE_MODAL_TITLE).text
        body_large_text = self.element_is_visible(self.locators.LARGE_MODAL_BODY).text
        return [title_small, len(body_small_text)], [title_large, len(body_large_text)]
