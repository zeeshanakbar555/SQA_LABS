
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Initialize Chrome browser
driver = webdriver.Chrome()
wait = WebDriverWait(driver, 20)

try:
    # Open browser
    driver.maximize_window()

    # Open DemoQA registration form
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

    # Click Submit using JavaScript
    driver.execute_script(
        "arguments[0].click();",
        submit_btn
    )

    print("Submit Button Clicked Successfully!")

    # Wait for form validation
    wait.until(
        lambda d: d.find_element(
            By.ID, "firstName"
        ).get_attribute("class").find("field-error") != -1
        or d.find_element(
            By.ID, "firstName"
        ).get_attribute("class").find("is-invalid") != -1
        or len(d.find_elements(By.CSS_SELECTOR, "input:invalid")) > 0
    )

    # Locate required fields
    first_name = driver.find_element(By.ID, "firstName")
    last_name = driver.find_element(By.ID, "lastName")
    mobile = driver.find_element(By.ID, "userNumber")

    # Display required field information
    print("\n========== REQUIRED FIELDS ==========")

    print("First Name Required:",
          first_name.get_attribute("required"))

    print("Last Name Required:",
          last_name.get_attribute("required"))

    print("Mobile Required:",
          mobile.get_attribute("required"))

    # Display field values
    print("\n========== FIELD VALUES ==========")

    print("First Name Value:",
          first_name.get_attribute("value"))

    print("Last Name Value:",
          last_name.get_attribute("value"))

    print("Mobile Value:",
          mobile.get_attribute("value"))

    # Check invalid fields
    print("\n========== VALIDATION CHECK ==========")

    invalid_fields = driver.find_elements(
        By.CSS_SELECTOR, "input:invalid"
    )

    if invalid_fields:
        for field in invalid_fields:
            print(
                field.get_attribute("id"),
                "is INVALID (Required)"
            )

        print("\nTEST PASSED: Empty form validation working!")

    else:
        print("No HTML invalid fields detected.")
        print("Check the form validation manually.")

except Exception as e:
    print("\nTEST FAILED!")
    print("Error:", e)

    # Save screenshot if an error occurs
    driver.save_screenshot("error_screenshot.png")
    print("Screenshot saved: error_screenshot.png")

finally:
    # Close browser
    driver.quit()
    print("\nBrowser Closed Successfully!")
