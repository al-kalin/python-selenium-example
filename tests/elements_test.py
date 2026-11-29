"""
Module containing automated tests for the Elements section
of the DemoQA application.

Verifies user interactions, form submissions, data validation,
and expected page behavior using Selenium WebDriver and pytest.
"""

import time
import random

from pages.elements_page import (
    ButtonsPage,
    CheckBoxPage,
    DynamicPropertiesPage,
    LinksPage,
    RadioButtonPage,
    TextBoxPage,
    UploadAndDownloadPage,
    WebTablePage,
)


class TestElements:
    """
    Test suite for the Elements module.

    Contains test cases for UI elements functionality.
    """

    class TestTextBox:
        """
        Test suite for the Text Box functionality.

        Covers form submission and validation of displayed data.
        """

        def test_text_box(self, driver):
            """
            Verify that the Text Box form accepts valid data
            and displays the submitted information correctly.

            Steps:
                1. Open the Text Box page.
                2. Fill in all form fields.
                3. Submit the form.
                4. Verify that the displayed data matches the input data.

            Expected result:
                All submitted values match the original input data.
            """
            text_box_page = TextBoxPage(driver, "https://demoqa.com/text-box")
            text_box_page.open()
            full_name, email, current_address, permanent_address = (
                text_box_page.fill_all_fields()
            )
            output_name, output_email, output_cur_addr, output_perm_addr = (
                text_box_page.check_filled_form()
            )
            assert full_name == output_name, "the full name does not match"
            assert email == output_email, "the email does not match"
            assert (
                current_address == output_cur_addr
            ), "the current address does not match"
            assert (
                permanent_address == output_perm_addr
            ), "the permanent address does not match"

    class TestCheckBox:
        """
        Test suite for the Check Box functionality.

        Covers checkbox selection and validation of selected items.
        """

        def test_check_box(self, driver):
            """
            Verify that randomly selected checkboxes are correctly displayed
            in the output result.

            Steps:
                1. Open the Check Box page.
                2. Expand the entire checkbox tree.
                3. Select random checkboxes.
                4. Retrieve the names of the selected checkboxes.
                5. Retrieve the checkbox names displayed in the output result.
                6. Verify that the selected checkboxes match the output result.

            Expected result:
                All selected checkboxes are correctly displayed in the output result.
            """
            check_box_page = CheckBoxPage(driver, "https://demoqa.com/checkbox")
            check_box_page.open()
            check_box_page.open_full_list()
            check_box_page.clicl_random_checkbox()
            input_checkbox = check_box_page.get_checked_checkboxes()
            output_result = check_box_page.get_output_result()
            assert input_checkbox == output_result, "checkboxes have not been selected"

    class TestRadioButton:
        """
        Test suite for the Radio Button functionality.

        Covers radio button selection and validation of selected options.
        """

        def test_radio_button(self, driver):
            """
            Verify that radio buttons can be selected and the correct
            selection results are displayed.

            Steps:
                1. Open the Radio Button page.
                2. Select the 'Yes' radio button and retrieve the output result.
                3. Select the 'Impressive' radio button and retrieve the output result.
                4. Select the 'No' radio button and retrieve the output result.
                5. Verify that each selection matches the expected output.

            Expected result:
                The selected radio button is correctly reflected in the output result:
                - 'Yes' displays 'Yes'.
                - 'Impressive' displays 'Impressive'.
                - 'No' displays 'No'.
            """
            radio_button_page = RadioButtonPage(
                driver, "https://demoqa.com/radio-button"
            )
            radio_button_page.open()
            radio_button_page.click_on_the_radio_button("yes")
            output_yes = radio_button_page.get_output_result()
            radio_button_page.click_on_the_radio_button("impressive")
            output_impressive = radio_button_page.get_output_result()
            radio_button_page.click_on_the_radio_button("no")
            output_no = radio_button_page.get_output_result()
            assert output_yes == "Yes", "'Yes' have not been selected"
            assert (
                output_impressive == "Impressive"
            ), "'Impressive' have not been selected"
            assert output_no == "No", "'No' have not been selected"

    class TestWebTable:
        """
        Test suite for the Web Tables functionality.

        Covers adding new records, searching for existing records,
        and validating displayed table data.
        """

        def test_web_table_add_person(self, driver):
            """
            Verify that a new person can be successfully added to the web table.

            Steps:
                1. Open the Web Tables page.
                2. Add a new person with randomly generated data.
                3. Retrieve the list of people displayed in the table.
                4. Verify that the newly added person is present in the table.

            Expected result:
                The newly added person is correctly displayed in the web table.
            """
            web_table_page = WebTablePage(driver, "https://demoqa.com/webtables")
            web_table_page.open()
            new_person = web_table_page.add_new_person()
            table_result = web_table_page.get_people_list()
            assert new_person in table_result, "The person was not added to the table."

        def test_web_table_search_person(self, driver):
            """
            Verify that the search functionality correctly filters table records.

            Steps:
                1. Open the Web Tables page.
                2. Add a new person with randomly generated data.
                3. Retrieve the list of people displayed in the table.
                4. Select a random keyword from the newly added person's data.
                5. Search for the selected keyword.
                6. Retrieve the filtered list of people.
                7. Verify that the number of displayed records has decreased.
                8. Verify that every displayed record contains the search keyword.

            Expected result:
                The table displays only records containing the search keyword,
                and the number of displayed records is smaller than before the search.
            """
            web_table_page = WebTablePage(driver, "https://demoqa.com/webtables")
            web_table_page.open()
            new_person = web_table_page.add_new_person()
            people_list = web_table_page.get_people_list()
            time.sleep(3)
            key_word = new_person[random.randint(0, 5)]
            web_table_page.search_some_person(key_word)
            search_people_list = web_table_page.get_people_list()
            assert len(people_list) > len(
                search_people_list
            ), "The number of displayed records did not decrease"
            for person in search_people_list:
                assert (
                    key_word in person
                ), f"Search word '{key_word}' not found in: {person.text}"

        def test_web_table_update_person_info(self, driver):
            """
            Verify that a person's information can be successfully updated
            in the web table.

            Steps:
                1. Open the Web Tables page.
                2. Add a new person with randomly generated data.
                3. Retrieve the last name of the newly added person.
                4. Search for the person using their last name.
                5. Update the person's information.
                6. Retrieve the updated table records.
                7. Verify that the updated age is displayed in the person's record.

            Expected result:
                The person's information is successfully updated,
                and the new age is correctly displayed in the table.
            """
            web_table_page = WebTablePage(driver, "https://demoqa.com/webtables")
            web_table_page.open()
            new_person_lastname = web_table_page.add_new_person()[1]
            time.sleep(3)
            web_table_page.search_some_person(new_person_lastname)
            age = web_table_page.update_person_info()
            row = web_table_page.get_people_list()
            assert age in row[0], "The person card has not been changed"

        def test_web_table_delete_person(self, driver):
            """
            Verify that a person can be successfully deleted from the web table.

            Steps:
                1. Open the Web Tables page.
                2. Add a new person with randomly generated data.
                3. Retrieve the email address of the newly added person.
                4. Search for the person using their email address.
                5. Delete the person's record.
                6. Retrieve the table records after deletion.
                7. Verify that the table contains no records.

            Expected result:
                The person's record is successfully deleted,
                and no matching records remain in the table.
            """
            web_table_page = WebTablePage(driver, "https://demoqa.com/webtables")
            web_table_page.open()
            new_person_email = web_table_page.add_new_person()[3]
            time.sleep(3)
            web_table_page.search_some_person(new_person_email)
            web_table_page.delete_person()
            row = web_table_page.get_people_list()
            print(row)
            print(new_person_email)
            assert not row, "The person was not deleted from the table."

    class TestButtonsPage:
        """
        Test suite for the Buttons page functionality.

        Covers double-click, right-click, and regular button interactions,
        verifying that the expected success messages are displayed.
        """

        def test_different_click_on_the_buttons(self, driver):
            """
            Verify that different click actions on buttons work correctly.

            Steps:
                1. Open the Buttons page.
                2. Perform a double-click on the Double Click button.
                3. Verify the displayed success message.
                4. Perform a right-click on the Right Click button.
                5. Verify the displayed success message.
                6. Perform a regular click on the Click Me button.
                7. Verify the displayed success message.

            Expected result:
                All three click actions are performed successfully,
                and the corresponding success messages are displayed.
            """
            button_page = ButtonsPage(driver, "https://demoqa.com/buttons")
            button_page.open()
            double = button_page.click_on_different_button("double")
            right = button_page.click_on_different_button("right")
            click = button_page.click_on_different_button("click")
            assert (
                double == "You have done a double click"
            ), "The double click button was not pressed"
            assert (
                right == "You have done a right click"
            ), "The right click button was not pressed"
            assert (
                click == "You have done a dynamic click"
            ), "The dynamic click button was not pressed"

    class TestLinksPage:
        """
        Test suite for the Links page functionality.

        Covers link navigation, opening links in new tabs, and
        validation of HTTP response status codes.
        """

        def test_check_simple_link(self, driver):
            """
            Verify that the Simple Link opens in a new tab
            and navigates to the correct URL.
            """
            links_page = LinksPage(driver, "https://demoqa.com/links")
            links_page.open()
            href_link, current_url = links_page.check_new_tab_simple_link()
            assert href_link == current_url, "the link is broken or url in incorrect"

        def test_bad_request_link(self, driver):
            """
            Verify that the Bad Request link returns HTTP status code 400.
            """
            links_page = LinksPage(driver, "https://demoqa.com/links")
            links_page.open()
            response_code = links_page.check_broken_link(
                "https://demoqa.com/bad-request", "BAD_REQUEST"
            )
            assert response_code == 400, "the link works or the status code is non 400"

        def test_moved_link(self, driver):
            """
            Verify that the Moved link returns HTTP status code 301.
            """
            links_page = LinksPage(driver, "https://demoqa.com/links")
            links_page.open()
            response_code = links_page.check_broken_link(
                "https://demoqa.com/moved", "MOVED_LINK"
            )
            assert response_code == 301, "the link works or the status code is non 301"

        def test_unauthorized_link(self, driver):
            """
            Verify that the Unauthorized link returns HTTP status code 401.
            """
            links_page = LinksPage(driver, "https://demoqa.com/links")
            links_page.open()
            response_code = links_page.check_broken_link(
                "https://demoqa.com/unauthorized", "UNAUTHORIZED"
            )
            assert response_code == 401, "the link works or the status code is non 401"

    class TestUploadAndDownload:
        """
        Test suite for the Upload and Download functionality.

        Covers file uploading and downloading, including verification
        of uploaded file names and downloaded file existence.
        """

        def test_upload_file(self, driver):
            """
            Verify that a file can be uploaded successfully.

            Checks that the uploaded file name matches the original
            generated file name.
            """

            upload_download_page = UploadAndDownloadPage(
                driver, "https://demoqa.com/upload-download"
            )
            upload_download_page.open()
            file_name, result = upload_download_page.upload_file()
            assert file_name == result, "the file has been uploaded"

        def test_download_file(self, driver):
            """
            Verify that a file can be downloaded successfully.

            Checks that the downloaded file exists after the download
            process is completed.
            """

            upload_download_page = UploadAndDownloadPage(
                driver, "https://demoqa.com/upload-download"
            )
            upload_download_page.open()
            check = upload_download_page.download_file()
            assert check is True, "the file has been downloaded"

    class TestDynamicProperties:
        """
        Test suite for the Dynamic Properties page.

        Covers dynamic button behavior, including button enablement,
        color changes, and delayed element visibility.
        """

        def test_enable_button(self, driver):
            """
            Verify that the button becomes enabled after 5 seconds.

            Checks that the button becomes clickable within the expected
            time after opening the page.
            """

            dynamic_properties_page = DynamicPropertiesPage(
                driver, "https://demoqa.com/dynamic-properties"
            )
            dynamic_properties_page.open()
            enable = dynamic_properties_page.check_enable_button()
            assert enable is True, "button did not enable after 5 second"

        def test_change_color(self, driver):
            """
            Verify that the button's text color changes after 5 seconds.

            Compares the button's initial and updated CSS color values.
            """

            dynamic_properties_page = DynamicPropertiesPage(
                driver, "https://demoqa.com/dynamic-properties"
            )
            dynamic_properties_page.open()
            color_before, color_after = dynamic_properties_page.check_change_of_color()
            assert color_before != color_after, "colors have not been changed."

        def test_appear_button(self, driver):
            """
            Verify that the hidden button appears after 5 seconds.

            Checks that the button becomes visible within the expected
            time after opening the page.
            """

            dynamic_properties_page = DynamicPropertiesPage(
                driver, "https://demoqa.com/dynamic-properties"
            )
            dynamic_properties_page.open()
            appear = dynamic_properties_page.check_appear_of_button()
            assert appear is True, "button did not appear after 5 second"
