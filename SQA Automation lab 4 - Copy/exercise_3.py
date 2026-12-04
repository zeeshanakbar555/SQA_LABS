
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

    # Click Prompt button
    driver.find_element(By.ID, "promtButton").click()

    # Wait until prompt alert appears
    WebDriverWait(driver, 10).until(
        EC.alert_is_present()
    )

    # Switch to prompt alert
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt message:", prompt.text)

    # Enter text in prompt
    prompt.send_keys("Hassan Raza")

    # Click OK
    prompt.accept()

    # Wait for result
    result = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "promptResult")
        )
    )

    # Print entered response
    print("Prompt response:", result.text)

finally:
    # Close browser
    driver.quit()
