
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

    # Click Prompt button
    driver.find_element(By.ID, "promtButton").click()

    # Wait for prompt dialog
    wait.until(EC.alert_is_present())

    # Switch to prompt
    prompt = driver.switch_to.alert

    # Print prompt message
    print("Prompt Message:", prompt.text)

    # Enter your name
    name = "Zeeshan Akbar"
    prompt.send_keys(name)

    # Click OK
    prompt.accept()

    # Wait for response text
    result = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "promptResult")
        )
    )

    # Print response
    print("Response Text:", result.text)

    # Verify entered name appears in response
    assert name in result.text

    print("Success: Name verified in response!")

finally:
    driver.quit()
