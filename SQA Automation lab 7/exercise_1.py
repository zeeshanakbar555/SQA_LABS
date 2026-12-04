
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    # Open browser
    driver.maximize_window()

    # Open DemoQA form
    driver.get("https://demoqa.com/automation-practice-form")

    print("Website Opened Successfully!")

    # Locate Submit button
    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )

    # Scroll to Submit button
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    # Click using JavaScript
    driver.execute_script(
        "arguments[0].click();",
        submit_btn
    )

    print("Submit Button Clicked Successfully!")

    # Locate First Name field
    first_name = wait.until(
        EC.visibility_of_element_located((By.ID, "firstName"))
    )

    # Get border color
    border_color = first_name.value_of_css_property(
        "border-color"
    )

    # Get border style
    border_style = first_name.value_of_css_property(
        "border-style"
    )

    # Get border width
    border_width = first_name.value_of_css_property(
        "border-width"
    )

    # Display results
    print("\n----- First Name Validation -----")

    print("First Name Value:",
          first_name.get_attribute("value"))

    print("First Name Border Color:", border_color)

    print("First Name Border Style:", border_style)

    print("First Name Border Width:", border_width)

    # Check validation
    if first_name.get_attribute("value") == "":
        print("\nTEST PASSED: First Name is empty.")

    else:
        print("\nTEST FAILED: First Name is not empty.")

except Exception as e:
    print("Error:", e)

    # Save screenshot if an error occurs
    driver.save_screenshot("border_color_error.png")

    print("Screenshot saved successfully!")

finally:
    # Close browser
    driver.quit()

    print("\nBrowser Closed Successfully!")
