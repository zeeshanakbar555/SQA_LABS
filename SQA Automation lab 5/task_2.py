
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    # --------------------------------
    # 1. IMPLICIT WAIT
    # --------------------------------

    driver.implicitly_wait(10)

    start_time = time.time()

    btn1 = driver.find_element(By.ID, "enableAfter")

    end_time = time.time()

    implicit_time = end_time - start_time

    print("Implicit Wait:")
    print("Button Text:", btn1.text)
    print("Time Taken:", round(implicit_time, 2), "seconds")

    # --------------------------------
    # 2. EXPLICIT WAIT
    # --------------------------------

    # Refresh page to reset dynamic behavior
    driver.refresh()

    wait = WebDriverWait(driver, 10)

    start_time = time.time()

    btn2 = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    end_time = time.time()

    explicit_time = end_time - start_time

    print("\nExplicit Wait:")
    print("Button Text:", btn2.text)
    print("Time Taken:", round(explicit_time, 2), "seconds")

finally:
    driver.quit()
