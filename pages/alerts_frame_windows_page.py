
from locators.alerts_frame_windows_page_locators import BrowserWindowsPageLocators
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
