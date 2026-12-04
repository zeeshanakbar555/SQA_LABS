
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    # First Name
    first_name = wait.until(
        EC.visibility_of_element_located((By.ID, "firstName"))
    )
    first_name.send_keys("Zeeshan")

    # Last Name
    last_name = driver.find_element(By.ID, "lastName")
    last_name.send_keys("Akbar")

    # Email
    email = driver.find_element(By.ID, "userEmail")
    email.send_keys("zeeshan@gmail.com")

    # Select Male Gender
    male_label = driver.find_element(
        By.XPATH, "//label[@for='gender-radio-1']"
    )
    male_label.click()

    # Get actual radio input
    male_radio = driver.find_element(
        By.ID, "gender-radio-1"
    )

    # Mobile Number
    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys("03001234567")

    # Verify values
    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Mobile:", mobile.get_attribute("value"))
    print("Male Selected:", male_radio.is_selected())

    # Assertions
    assert first_name.get_attribute("value") == "Zeeshan"
    assert last_name.get_attribute("value") == "Akbar"
    assert email.get_attribute("value") == "zeeshan@gmail.com"
    assert mobile.get_attribute("value") == "03001234567"
    assert male_radio.is_selected()

    print("All form values verified successfully!")

    time.sleep(3)

finally:
    driver.quit()
