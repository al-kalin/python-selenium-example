from pages.alerts_frame_windows_page import (
    AlertsPage,
    BrowserWindowsPage,
    FramesPage,
    ModalDialogsPage,
    NestedFramesPage,
)


class TestAlertsFrameWindows:

    class TestBrowserWindows:
        """
        Test suite for browser tabs and windows functionality.

        Contains tests for opening new tabs and separate browser windows.
        """

        def test_new_tab(self, driver):
            """
            Verify that a new browser tab opens successfully.

            Checks whether the newly opened tab displays the expected text.
            """

            browser_windows_page = BrowserWindowsPage(
                driver, "https://demoqa.com/browser-windows"
            )
            browser_windows_page.open()
            text_result = browser_windows_page.check_opened("new_tab")
            assert (
                text_result == "This is a sample page"
            ), "the new tab has not opened or an incorrect tab has opened"

        def test_new_window(self, driver):
            """
            Verify that a new browser window opens successfully.

            Checks whether the newly opened window displays the expected text.
            """

            browser_windows_page = BrowserWindowsPage(
                driver, "https://demoqa.com/browser-windows"
            )
            browser_windows_page.open()
            text_result = browser_windows_page.check_opened("new_window")
            assert (
                text_result == "This is a sample page"
            ), "the new window has not opened or an incorrect window has opened"

    class TestAlerts:
        """
        Test suite for JavaScript alerts functionality.

        Contains tests for simple alerts, delayed alerts,
        confirmation boxes, and prompt boxes.
        """

        def test_see_alert(self, driver):
            """
            Verify that a simple JavaScript alert appears.

            Checks whether the alert displays the expected message.
            """

            alerts_page = AlertsPage(driver, "https://demoqa.com/alerts")
            alerts_page.open()
            alert_text = alerts_page.check_see_alert()
            assert alert_text == "You clicked a button", "Alert did not show up"

        def test_alert_appear_after_5_sec(self, driver):
            """
            Verify that an alert appears after a five-second delay.

            Checks whether the delayed alert displays the expected message.
            """

            alerts_page = AlertsPage(driver, "https://demoqa.com/alerts")
            alerts_page.open()
            alert_text = alerts_page.check_alert_appear_5_sec()
            assert (
                alert_text == "This alert appeared after 5 seconds"
            ), "Alert did not show up"

        def test_confirm_alert(self, driver):
            """
            Verify that a confirmation alert can be handled.

            Checks whether the page displays the correct result
            after the alert is randomly accepted or dismissed.
            """

            alerts_page = AlertsPage(driver, "https://demoqa.com/alerts")
            alerts_page.open()
            text_result, action = alerts_page.check_confirm_box_alert()
            assert text_result == f"You selected {action}", "Alert did not show up"

        def test_prompt_alert(self, driver):
            """
            Verify that a prompt alert accepts and displays entered text.

            Checks whether the randomly generated text entered into
            the prompt alert appears in the resulting page message.
            """

            alerts_page = AlertsPage(driver, "https://demoqa.com/alerts")
            alerts_page.open()
            text, text_result = alerts_page.check_prompt_box_alert()
            assert (
                text in text_result
            ), "Prompt alert result does not contain the entered text"

    class TestFramesPage:
        """
        Test suite for the Frames page.

        Contains test cases for verifying frame content and dimensions.
        """

        def test_frames(self, driver):
            """
            Verify that both frames display the expected content and dimensions.

            Checks the heading text, width, and height of the first and
            second frames.

            Args:
                driver: Selenium WebDriver fixture used to interact with the browser.
            """
            frames_page = FramesPage(driver, "https://demoqa.com/frames")
            frames_page.open()
            result_frame1 = frames_page.check_frame("frame1")
            result_frame2 = frames_page.check_frame("frame2")
            assert result_frame1 == [
                "This is a sample page",
                "500px",
                "350px",
            ], "Frame 1 content or dimensions are incorrect"
            assert result_frame2 == [
                "This is a sample page",
                "100px",
                "100px",
            ], "Frame 2 content or dimensions are incorrect"

    class TestNestedFramesPage:
        """
        Test suite for the Nested Frames page.

        Contains test cases for verifying parent and child frame functionality.
        """

        def test_nested_frames(self, driver):
            """
            Verify that the parent frame and its nested child frame exist.

            Checks whether the expected text is displayed inside both
            the parent frame and the child iframe.

            Args:
                driver: Selenium WebDriver fixture used to interact with the browser.
            """

            nested_frames_page = NestedFramesPage(
                driver, "https://demoqa.com/nestedframes"
            )
            nested_frames_page.open()
            parent_text, child_text = nested_frames_page.check_nested_frames()
            assert parent_text == "Parent frame", "Parent frame does not exist"
            assert child_text == "Child Iframe", "Child frame does not exist"

    class TestModalDialogPage:
        """
        Test suite for the Modal Dialogs page.

        Contains test cases for verifying small and large modal dialogs.
        """

        def test_modal_dialogs(self, driver):
            """
            Verify that small and large modal dialogs display the expected content.

            Checks the titles of both modal dialogs and verifies that
            the large modal contains more text than the small modal.

            Args:
                driver: Selenium WebDriver fixture used to interact with the browser.
            """

            modal_dialogs_page = ModalDialogsPage(
                driver, "https://demoqa.com/modal-dialogs"
            )
            modal_dialogs_page.open()
            small_modal, large_modal = modal_dialogs_page.check_modal_dialog()
            assert (
                small_modal[1] < large_modal[1]
            ), "text from small dialog is less then text from large dialog"
            assert small_modal[0] == "Small Modal", "The header is not 'Small Modal'"
            assert large_modal[0] == "Large Modal", "The header is not 'Large Modal'"
