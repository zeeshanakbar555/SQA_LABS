
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")

    wait = WebDriverWait(driver, 15)

    # Locate Wikipedia header
    header = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "www-wikipedia-org")
        )
    )

    # Capture only header section
    header.screenshot("wikipedia_header.png")

    print("Header screenshot saved successfully!")

finally:
    driver.quit()
