
from selenium import webdriver
from selenium.webdriver.common.by import By

# Open Chrome browser
driver = webdriver.Chrome()

try:
    # Apply 10-second implicit wait globally
    driver.implicitly_wait(10)

    # Open DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Locate button that becomes available after a delay
    btn = driver.find_element(By.ID, "enableAfter")

    # Print button text
    print("Button text:", btn.text)

    print("Button located successfully!")

finally:
    # Close browser
    driver.quit()
