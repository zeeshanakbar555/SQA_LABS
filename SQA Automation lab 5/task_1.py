
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Open DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")

    # Create explicit wait
    wait = WebDriverWait(driver, 15)

    # --------------------------------
    # 1. ENABLE AFTER BUTTON
    # --------------------------------

    enable_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enable_btn.click()

    print("1. Enable After button clicked successfully!")

    # --------------------------------
    # 2. COLOR CHANGE BUTTON
    # --------------------------------

    color_btn = driver.find_element(By.ID, "colorChange")

    # Wait until button changes to red
    wait.until(
        lambda d: "text-danger" in color_btn.get_attribute("class")
    )

    print("2. Color Change button text:", color_btn.text)
    print("Color changed successfully!")

    # --------------------------------
    # 3. VISIBLE AFTER BUTTON
    # --------------------------------

    visible_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )

    visible_btn.click()

    print("3. Visible After button clicked successfully!")

    print("\nAll dynamic elements handled successfully!")

finally:
    # Close browser
    driver.quit()
