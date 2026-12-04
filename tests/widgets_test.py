from pages.widgets_page import AccordianPage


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
