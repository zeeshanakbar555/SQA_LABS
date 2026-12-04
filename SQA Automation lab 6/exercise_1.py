
from selenium import webdriver
import time

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")

    # Maximize browser window
    driver.maximize_window()

    # Wait for page to render
    time.sleep(2)

    # Save screenshot
    driver.save_screenshot("wikipedia_screenshot.png")

    print("Screenshot saved successfully!")

    # Get screenshot in Base64 format
    screenshot_b64 = driver.get_screenshot_as_base64()

    print("Base64 characters:", len(screenshot_b64))

    # Get screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()

    print("PNG bytes:", len(screenshot_bytes))

finally:
    # Close browser
    driver.quit()
