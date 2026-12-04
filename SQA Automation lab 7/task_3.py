
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.maximize_window()

    # Open a local HTML test page
    html = """
    <html>
    <head>
        <title>Password Validation Test</title>
        <script>
            function validatePassword() {
                let password = document.getElementById("password").value;
                let confirmPassword = document.getElementById("confirmPassword").value;
                let error = document.getElementById("passwordError");

                if (password !== confirmPassword) {
                    error.innerText = "Passwords do not match!";
                    return false;
                }

                error.innerText = "Passwords match!";
                return false;
            }
        </script>
    </head>
    <body>
        <h2>Registration Form</h2>

        <form onsubmit="return validatePassword()">
            <label>Password:</label>
            <input type="password" id="password"><br><br>

            <label>Confirm Password:</label>
            <input type="password" id="confirmPassword"><br><br>

            <button type="submit" id="submit">Register</button>
            <p id="passwordError"></p>
        </form>
    </body>
    </html>
    """

    # Load test HTML
    driver.get("data:text/html;charset=utf-8," + html)

    # Locate password fields
    password = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )

    confirm_password = driver.find_element(
        By.ID, "confirmPassword"
    )

    # Enter different passwords
    password.send_keys("Password123")
    confirm_password.send_keys("Password456")

    # Click submit
    submit_btn = driver.find_element(By.ID, "submit")
    submit_btn.click()

    # Wait for error message
    error_message = wait.until(
        EC.visibility_of_element_located((By.ID, "passwordError"))
    )

    # Display results
    print("\n--- Password Validation Results ---")

    print("Password:", password.get_attribute("value"))

    print("Confirm Password:",
          confirm_password.get_attribute("value"))

    print("Error Message:", error_message.text)

    # Verify test result
    if error_message.text == "Passwords do not match!":
        print("\nTEST PASSED: Password mismatch detected!")
    else:
        print("\nTEST FAILED: Password mismatch not detected!")

except Exception as e:
    print("Error:", e)
    driver.save_screenshot("password_error.png")

finally:
    driver.quit()
    print("\nBrowser Closed Successfully!")
