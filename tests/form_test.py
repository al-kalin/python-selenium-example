"""
Module containing automated tests for the DemoQA Registration Form.

Uses Selenium WebDriver and pytest to verify form submission
and validation of the displayed registration data.
"""

from pages.form_page import FormPage


class TestForm:
    """
    Test suite for the Form module.

    Contains test cases for UI elements functionality.
    """

    class TestFormPage:
        """
        Test cases for the DemoQA Registration Form page.

        Verifies form field interactions, successful form submission,
        and correctness of the displayed registration data.
        """

        def test_form(self, driver):
            """
            Verify that the Registration Form can be successfully completed
            and submitted with randomly generated data.

            Steps:
                1. Open the DemoQA Registration Form page.
                2. Fill in all form fields with randomly generated data.
                3. Submit the registration form.
                4. Retrieve the submitted data displayed on the page.
                5. Compare the submitted data with the displayed results.

            Expected result:
                The registration form is successfully submitted,
                and all displayed data matches the submitted information.
            """

            form_page = FormPage(driver, "https://demoqa.com/automation-practice-form")
            form_page.open()
            person_info = form_page.fill_form_fields()
            result = form_page.form_result()
            assert person_info == result, "the form has not been filled"
