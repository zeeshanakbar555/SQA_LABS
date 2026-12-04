
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Open DemoQA Alerts page
    driver.get("https://demoqa.com/alerts")

    # Trigger JavaScript alert
    driver.find_element(By.ID, "alertButton").click()

    # Wait until alert appears
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to alert
    alert = driver.switch_to.alert

    # Print alert text
    print("Alert text:", alert.text)

    # Accept alert (Click OK)
    alert.accept()

    print("Alert accepted.")

finally:
    # Close browser
    driver.quit()
