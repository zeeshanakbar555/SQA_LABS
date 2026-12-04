
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    # Open browser
    driver.maximize_window()

    # Open DemoQA form
    driver.get("https://demoqa.com/automation-practice-form")

    print("Website Opened Successfully!")

    # Invalid email test cases
    invalid_emails = [
        "notanemail",
        "missing@",
        "@nodomain.com",
        "user@.com"
    ]

    # Valid email
    valid_email = "test@example.com"

    # Locate email field
    email_field = wait.until(
        EC.visibility_of_element_located((By.ID, "userEmail"))
    )

    # Locate Submit button
    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )

    # Scroll to Submit button
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    print("\n========== INVALID EMAIL TESTING ==========")

    # Test invalid emails
    for email in invalid_emails:

        # Clear previous email
        email_field.clear()

        # Enter invalid email
        email_field.send_keys(email)

        # Check HTML email validation
        validation_message = driver.execute_script(
            "return arguments[0].validationMessage;",
            email_field
        )

        is_valid = driver.execute_script(
            "return arguments[0].checkValidity();",
            email_field
        )

        print("\nEmail:", email)
        print("Is Valid:", is_valid)
        print("Validation Message:", validation_message)

        # Submit form using JavaScript
        driver.execute_script(
            "arguments[0].click();",
            submit_btn
        )

        print("--------------------------")

    # Test valid email
    print("\n========== VALID EMAIL TESTING ==========")

    email_field.clear()
    email_field.send_keys(valid_email)

    valid_message = driver.execute_script(
        "return arguments[0].validationMessage;",
        email_field
    )

    valid_status = driver.execute_script(
        "return arguments[0].checkValidity();",
        email_field
    )

    print("Valid Email Entered:",
          email_field.get_attribute("value"))

    print("Is Valid:", valid_status)

    print("Validation Message:", valid_message)

    if valid_status:
        print("\nTEST PASSED: Valid email format accepted!")

    else:
        print("\nTEST FAILED: Valid email rejected!")

    print("\nEmail Validation Testing Completed!")

except Exception as e:
    print("Error:", e)

    driver.save_screenshot("email_validation_error.png")

    print("Error screenshot saved!")

finally:
    driver.quit()
    print("Browser Closed Successfully!")
