"""
Module containing the FormPage class for the DemoQA Registration Form.

Provides methods for filling out the registration form, uploading files,
selecting form options, submitting data, and retrieving registration results.
"""

import os
import re

from selenium.webdriver import Keys

from generator.generator import generated_file, generated_person, generator_subjects
from locators.form_page_locators import FormPageLocators
from pages.base_page import BasePage


class FormPage(BasePage):
    """
    Page Object class for the Form page.

    Provides methods for interacting with the form.
    """

    locators = FormPageLocators()

    def fill_form_fields(self):
        """
        Fill in all fields of the Registration Form using randomly generated data.

        Steps:
            1. Generate random personal information, a subject, and a file.
            2. Fill in the first name, last name, and email fields.
            3. Select a random gender option.
            4. Enter the mobile number.
            5. Select the date of birth.
            6. Enter and select a random subject.
            7. Select a random hobby option.
            8. Upload the generated file and remove it from the local directory.
            9. Enter the current address.
            10. Select a state and city.
            11. Submit the registration form.
            12. Collect and return the submitted personal information.

        Returns:
            list: A list containing the submitted full name, email, gender,
            mobile number, date of birth, subject, hobby, file name,
            current address, state, and city.
        """

        person_info = next(generated_person())
        subject = generator_subjects()
        file_path, file_name = generated_file()

        self.element_is_visible(self.locators.FIRST_NAME).send_keys(
            person_info.first_name
        )
        self.element_is_visible(self.locators.LAST_NAME).send_keys(
            person_info.last_name
        )
        self.element_is_visible(self.locators.EMAIL).send_keys(person_info.email)
        # radio button
        gender_locator = self.locators.GENDER
        self.element_is_visible(gender_locator).click()
        gender = self.element_is_visible(gender_locator).text
        # number input
        self.element_is_visible(self.locators.MOBILE).send_keys(person_info.mobile)
        # date input
        birth_date = person_info.date_of_birth.strftime("%d %b %Y")
        date_of_birth_field = self.element_is_visible(self.locators.DATE_OF_BIRTH)
        date_of_birth_field.send_keys(Keys.COMMAND, "a")
        date_of_birth_field.send_keys(birth_date)
        date_of_birth_field.send_keys(Keys.RETURN)
        # autocomplete serch box
        self.element_is_visible(self.locators.SUBJECTS).send_keys(subject)
        self.element_is_visible(self.locators.SUBJECTS).send_keys(Keys.RETURN)
        # check box input
        self.element_is_visible(self.locators.HOBBIES).click()
        hobbie = self.element_is_visible(self.locators.HOBBIES).text
        # upload file
        self.element_is_present(self.locators.FILE_INPUT).send_keys(file_path)
        os.remove(file_path)
        # text area
        self.element_is_visible(self.locators.CURRENT_ADDRESS).send_keys(
            person_info.current_address
        )
        # select input
        self.element_is_visible(self.locators.STATE_SELECT).click()
        self.element_is_visible(self.locators.STATE_INPUT).click()
        state = self.element_is_visible(self.locators.STATE_VALUE).text
        self.element_is_visible(self.locators.CITY_SELECT).click()
        self.element_is_visible(self.locators.CITY_INPUT).click()
        city = self.element_is_visible(self.locators.CITY_VALUE).text
        self.element_is_visible(self.locators.SUBMIT_BUTTON).click()
        full_person_data = [
            person_info.first_name + " " + person_info.last_name,
            person_info.email,
            gender,
            person_info.mobile,
            person_info.date_of_birth.strftime("%d %B %Y"),
            subject,
            hobbie,
            file_name,
            person_info.current_address.replace("\n", " ").replace(", ", " "),
            state + " " + city,
        ]
        return full_person_data

    def form_result(self):
        """
        Retrieve and organize the submitted registration form data.

        Steps:
            1. Locate all elements containing the registration results.
            2. Scroll to each result element.
            3. Extract the text content from each element.
            4. Replace commas and following whitespace with spaces.
            5. Return the extracted data as a list.

        Returns:
            list: A list containing the submitted registration details
            displayed in the results table.
        """

        result_list = self.elements_are_present(self.locators.RESULT_TABLE)
        data = []
        for item in result_list:
            self.go_to_element(item)
            data.append(re.sub(r",\s*", " ", item.text))
        return data
