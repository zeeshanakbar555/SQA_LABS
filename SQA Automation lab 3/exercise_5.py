
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open DemoQA Registration Form
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

# Locate available gender radio options
male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

# Display available options
print("Available Gender Options: Male, Female, Other")

# Select Male
driver.find_element(
    By.XPATH, "//label[@for='gender-radio-1']"
).click()

time.sleep(1)

# Verify Male selection
print("Male Selected:", male.is_selected())

assert male.is_selected() == True

# Select Female
driver.find_element(
    By.XPATH, "//label[@for='gender-radio-2']"
).click()

time.sleep(1)

# Verify radio button states
print("After Selecting Female:")
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())
print("Other Selected:", other.is_selected())

# Verify only Female is selected
assert female.is_selected() == True
assert male.is_selected() == False
assert other.is_selected() == False

print("Success: Only one gender option is selected!")

# Close browser
driver.quit()
