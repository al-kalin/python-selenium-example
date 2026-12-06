import random
import time

from selenium.common import TimeoutException
from selenium.webdriver import Keys
from selenium.webdriver.support.ui import WebDriverWait

from generator.generator import generator_color
from locators.widgets_page_locators import (
    AccordianPageLocators,
    AutoCompletePageLocators,
)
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


class AutoCompletePage(BasePage):
    """
    Represent the Auto Complete page and provide methods for interacting
    with single-value and multi-value autocomplete fields.

    Inherits from:
        BasePage: Provides common browser interaction methods.
    """

    locators = AutoCompletePageLocators()

    def fill_input_multi(self):
        """
        Fill the multi-value autocomplete field with randomly selected colors.

        Selects between 2 and 5 unique colors from the available color list,
        enters each color, and confirms it by pressing Enter.

        Returns:
            list: A list of selected color names.
        """

        colors = random.sample(
            next(generator_color()).color_name, k=random.randint(2, 5)
        )
        for color in colors:
            input_multi = self.element_is_visible(self.locators.MULTIPLE_INPUT)
            input_multi.send_keys(color)
            time.sleep(1)
            input_multi.send_keys(Keys.ENTER)
        return colors

    def remove_value_from_multi(self):
        """
        Remove one color from the multi-value autocomplete field.

        Returns:
            tuple: A tuple containing the number of selected colors
                before and after removing one color.
        """

        count_value_before = len(
            self.elements_are_present(self.locators.MULTIPLE_VALUE)
        )
        remove_button_list = self.elements_are_visible(
            self.locators.MULTIPLE_VALUE_REMOVE
        )
        for value in remove_button_list:
            value.click()
            break
        count_value_after = len(self.elements_are_present(self.locators.MULTIPLE_VALUE))
        return count_value_before, count_value_after

    def remove_all_values_from_multi(self):
        """
        Remove all colors from the multi-value autocomplete field.

        Returns:
            int: The number of colors remaining after removal.
        """

        self.element_is_present(self.locators.MULTIPLE_VALUE_REMOVE_ALL).click()
        count_of_colors = len(
            self.elements_are_present_or_empty(self.locators.MULTIPLE_VALUE)
        )
        return count_of_colors

    def check_color_in_multi(self):
        """
        Retrieve all selected colors from the multi-value autocomplete field.

        Returns:
            list: A list of selected color names.
        """

        color_list = self.elements_are_present(self.locators.MULTIPLE_VALUE)
        colors = []
        for color in color_list:
            colors.append(color.text)
        return colors

    def fill_input_single(self):
        """
        Fill the single-value autocomplete field with a randomly selected color.

        Selects one color from the available color list, enters it,
        and confirms it by pressing Enter.

        Returns:
            str: The selected color name.
        """

        color = random.sample(next(generator_color()).color_name, k=1)
        input_singl = self.element_is_present(self.locators.SINGLE_INPUT)
        input_singl.send_keys(color[0])
        time.sleep(1)
        input_singl.send_keys(Keys.ENTER)
        return color[0]

    def check_color_in_single(self):
        """
        Retrieve the selected color from the single-value autocomplete field.

        Returns:
            str: The selected color name.
        """

        color = self.element_is_present(self.locators.SINGLE_VALUE)
        return color.text
