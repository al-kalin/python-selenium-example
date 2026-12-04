from selenium.common import TimeoutException

from locators.widgets_page_locators import AccordianPageLocators
from pages.base_page import BasePage


class AccordianPage(BasePage):
    """
    Page object for the Accordian page.

    Inherits common browser interaction methods from BasePage.
    Provides functionality for expanding accordion sections
    and retrieving their content.
    """

    locators = AccordianPageLocators()

    def check_accordian(self, accordian_num):
        """
        Expands the specified accordian section and retrieves its information.

        Checks the section's aria-expanded attribute to determine whether
        it is already expanded. If the section is collapsed, clicks its title
        to expand it and retrieves the displayed content.

        Args:
            accordian_num (str): Accordian section identifier.
                Accepted values are 'first', 'second', and 'third'.

        Returns:
            list: A list containing:
                - str: Title of the selected accordian section.
                - int: Length of the section's displayed content.

        Raises:
            KeyError: If an unsupported accordian section identifier is provided.
        """

        accordian = {
            "first": {
                "title": self.locators.SECTION_FIRST,
                "content": self.locators.SECTION_CONTENT_FIRST,
            },
            "second": {
                "title": self.locators.SECTION_SECOND,
                "content": self.locators.SECTION_CONTENT_SECOND,
            },
            "third": {
                "title": self.locators.SECTION_THIRD,
                "content": self.locators.SECTION_CONTENT_THIRD,
            },
        }
        section_title = self.element_is_visible(accordian[accordian_num]["title"])
        if section_title.get_attribute("aria-expanded") != "true":
            section_title.click()
        section_content = self.element_is_visible(
            accordian[accordian_num]["title"]
        ).text
        return [section_title.text, len(section_content)]
