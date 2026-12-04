from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome browser
driver = webdriver.Chrome()

# Open a page containing a form
driver.get("https://www.w3schools.com/html/html_forms.asp")

# Find all input elements of type text using CSS Selector
inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

# Print total number of matching elements
print("Total text input fields:", len(inputs))

# Print identifying attribute for each input
for field in inputs:
    print("Input ID:", field.get_attribute("id"))

# Close browser
driver.quit()