
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Click Confirm button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait until alert appears
    WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    # Switch to alert
    confirm = driver.switch_to.alert

    # Print alert message
    print("Confirm text:", confirm.text)

    # Click Cancel (Dismiss)
    confirm.dismiss()

    # Wait for page result
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    # Print result
    print("Page result:", result.text)

finally:
    # Close browser
    driver.quit()
