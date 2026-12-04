
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

# Open DemoQA Select Menu
driver.get("https://demoqa.com/select-menu")

time.sleep(2)

# Locate standard HTML dropdown
dropdown_element = driver.find_element(By.ID, "oldSelectMenu")

# Create Select object
dropdown = Select(dropdown_element)

# Select option by visible text
dropdown.select_by_visible_text("Yellow")

selected = dropdown.first_selected_option
print("Selected by Visible Text:", selected.text)

# Select option by index
dropdown.select_by_index(2)

selected = dropdown.first_selected_option
print("Selected by Index:", selected.text)

# Select option by value
dropdown.select_by_value("4")

selected = dropdown.first_selected_option
print("Selected by Value:", selected.text)

# Close browser
time.sleep(2)
driver.quit()
