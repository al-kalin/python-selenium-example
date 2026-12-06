import time

from pages.widgets_page import AccordianPage, AutoCompletePage


class TestWidgets:
    class TestAccordianPage:
        """
        Test suite for the Accordian page.

        Contains test cases for verifying accordian sections,
        their titles, and displayed content.
        """

        def test_accordian_section(self, driver):
            """
            Verify that all three accordian sections display the expected content.

            Checks the title of each section and verifies that its content
            is present and contains text.

            Args:
                driver: Selenium WebDriver fixture used to interact with the browser.
            """

            accordian_page = AccordianPage(driver, "https://demoqa.com/accordian")
            accordian_page.open()
            first_title, first_content = accordian_page.check_accordian("first")
            second_title, second_content = accordian_page.check_accordian("second")
            third_title, third_content = accordian_page.check_accordian("third")
            assert (
                first_title == "What is Lorem Ipsum?" and first_content > 0
            ), "Incorrect title or missing text"
            assert (
                second_title == "Where does it come from?" and second_content > 0
            ), "Incorrect title or missing text"
            assert (
                third_title == "Why do we use it?" and third_content > 0
            ), "Incorrect title or missing text"

    class TestAutoCompletePage:
        """
        Test the single-value and multi-value autocomplete functionality.

        Tests cover adding colors to autocomplete fields, retrieving selected
        values, and removing individual or all selected colors.
        """

        def test_fill_multi_autocomplete(self, driver):
            """
            Verify that multiple colors can be added to the autocomplete field.

            Args:
                driver: Selenium WebDriver fixture.

            Asserts:
                The list of added colors matches the displayed selected colors.
            """

            autocomplete_page = AutoCompletePage(
                driver, "https://demoqa.com/auto-complete"
            )
            autocomplete_page.open()
            colors = autocomplete_page.fill_input_multi()
            colors_result = autocomplete_page.check_color_in_multi()
            assert colors == colors_result, "the added colors are missing in the input"

        def test_remove_value_from_multi(self, driver):
            """
            Verify that one selected color can be removed from the autocomplete field.

            Args:
                driver: Selenium WebDriver fixture.

            Asserts:
                The number of selected colors decreases after removal.
            """

            autocomplete_page = AutoCompletePage(
                driver, "https://demoqa.com/auto-complete"
            )
            autocomplete_page.open()
            autocomplete_page.fill_input_multi()
            count_value_before, count_value_after = (
                autocomplete_page.remove_value_from_multi()
            )
            assert count_value_before != count_value_after, "value was not deleted"

        def test_remove_all_values_from_multi(self, driver):
            """
            Verify that all selected colors can be removed from the autocomplete field.

            Args:
                driver: Selenium WebDriver fixture.

            Asserts:
                No selected colors remain after removal.
            """

            autocomplete_page = AutoCompletePage(
                driver, "https://demoqa.com/auto-complete"
            )
            autocomplete_page.open()
            autocomplete_page.fill_input_multi()
            count_of_colors = autocomplete_page.remove_all_values_from_multi()
            assert count_of_colors == 0, "values ware not deleted"

        def test_fill_single_autocomplete(self, driver):
            """
            Verify that a single color can be added to the autocomplete field.

            Args:
                driver: Selenium WebDriver fixture.

            Asserts:
                The added color matches the displayed selected color.
            """

            autocomplete_page = AutoCompletePage(
                driver, "https://demoqa.com/auto-complete"
            )
            autocomplete_page.open()
            color = autocomplete_page.fill_input_single()
            color_result = autocomplete_page.check_color_in_single()
            assert color == color_result, "the added color is missing in the input"
