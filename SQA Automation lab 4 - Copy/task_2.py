
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    wait = WebDriverWait(driver, 10)

    # Click Confirm button
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation alert
    wait.until(EC.alert_is_present())

    # Switch to alert
    confirm = driver.switch_to.alert

    # Print alert message
    print("Confirm Alert:", confirm.text)

    # Dismiss alert (Click Cancel)
    confirm.dismiss()

    # Capture result text from webpage
    result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    # Print result
    print("Page Result:", result.text)

finally:
    driver.quit()
