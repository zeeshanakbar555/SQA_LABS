
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # --------------------------------
    # 1. SIMPLE ALERT
    # --------------------------------

    driver.find_element(By.ID, "alertButton").click()

    wait.until(EC.alert_is_present())

    simple_alert = driver.switch_to.alert

    print("Simple Alert:", simple_alert.text)

    simple_alert.accept()

    print("Simple Alert: Accepted")

    # --------------------------------
    # 2. CONFIRMATION ALERT
    # --------------------------------

    driver.find_element(By.ID, "confirmButton").click()

    wait.until(EC.alert_is_present())

    confirm_alert = driver.switch_to.alert

    print("Confirm Alert:", confirm_alert.text)

    # Click Cancel
    confirm_alert.dismiss()

    confirm_result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "confirmResult")
        )
    )

    print("Confirm Result:", confirm_result.text)

    # --------------------------------
    # 3. PROMPT ALERT
    # --------------------------------

    driver.find_element(By.ID, "promtButton").click()

    wait.until(EC.alert_is_present())

    prompt_alert = driver.switch_to.alert

    print("Prompt Alert:", prompt_alert.text)

    # Enter name
    prompt_alert.send_keys("zeeshan")

    # Click OK
    prompt_alert.accept()

    prompt_result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "promptResult")
        )
    )

    print("Prompt Result:", prompt_result.text)

    print("\nAll Three Alerts Handled Successfully!")

finally:
    # Close browser
    driver.quit()
