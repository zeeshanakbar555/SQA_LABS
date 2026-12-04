from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    mobile_field = driver.find_element(By.ID, "userNumber")

    # Enter alphabetical characters
    mobile_field.send_keys("ABCDEF")

    entered_value = mobile_field.get_attribute("value")

    print("Entered Alphabetical Characters: ABCDEF")
    print("Actual Mobile Field Value:", entered_value)

    if entered_value == "":
        print("Test Passed: Alphabetical characters were not accepted.")
    else:
        print("Test Result: Field contains:", entered_value)

finally:
    driver.quit()