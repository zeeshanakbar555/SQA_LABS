
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open Google website
    driver.get("https://www.google.com")

    # Wait until Google logo is visible
    wait = WebDriverWait(driver, 15)

    logo = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "hplogo")
        )
    )

    # Save only logo element as an image
    logo.screenshot("google_logo.png")

    print("Element screenshot saved successfully!")

finally:
    # Close browser
    driver.quit()
