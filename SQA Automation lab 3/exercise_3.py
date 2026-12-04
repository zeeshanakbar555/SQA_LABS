
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open DemoQA Registration Form
driver.get("https://demoqa.com/automation-practice-form")

wait = WebDriverWait(driver, 10)

# Fill First Name
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Zeeshan")

# Fill Last Name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Akbar")

# Fill Email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("zeeshan@gmail.com")

# Select Gender (Male)
gender = driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
)
gender.click()

# Enter Mobile Number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("03001234567")

# Verify Entered Values
print("First Name:", first_name.get_attribute("value"))
print("Last Name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Mobile:", mobile.get_attribute("value"))
print("Gender Selected:", gender.is_selected())

# Verify values
assert first_name.get_attribute("value") == "Zeeshan"
assert last_name.get_attribute("value") == "Akbar"
assert email.get_attribute("value") == "zeeshan@gmail.com"
assert mobile.get_attribute("value") == "03001234567"
assert gender.is_selected()

print("All form values verified successfully!")

# Keep browser open briefly
time.sleep(3)

# Close browser
driver.quit()
