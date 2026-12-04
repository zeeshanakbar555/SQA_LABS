
import unittest
from selenium import webdriver
from datetime import datetime


class ScreenshotTest(unittest.TestCase):

    # Setup browser
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    # Test method
    def test_page_title(self):

        try:
            # Open Google
            self.driver.get("https://www.google.com")

            # Check page title
            self.assertIn("Google", self.driver.title)

            print("Test Passed!")

        except AssertionError:

            # Generate timestamp
            timestamp = datetime.now().strftime(
                "%Y-%m-%d_%H-%M-%S"
            )

            # Create screenshot filename
            filename = f"failure_{timestamp}.png"

            # Save screenshot
            self.driver.save_screenshot(filename)

            print("Test Failed!")
            print("Screenshot saved:", filename)

            # Report test failure
            raise

    # Close browser
    def tearDown(self):
        self.driver.quit()


# Run test
if __name__ == "__main__":
    unittest.main()
