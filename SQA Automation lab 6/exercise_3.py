
import unittest
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    # Runs before test
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    # Test method
    def test_page_title(self):

        try:
            # Open Google
            self.driver.get("https://www.google.com")

            # Check page title
            assert "Google" in self.driver.title

            print("Test Passed: Google title found!")

        except AssertionError:

            # Capture screenshot if assertion fails
            self.driver.save_screenshot(
                "failure_screenshot.png"
            )

            print("Test Failed: Screenshot saved!")

            # Report failure to unittest
            raise

    # Runs after test
    def tearDown(self):
        self.driver.quit()


# Run unittest
if __name__ == "__main__":
    unittest.main()
