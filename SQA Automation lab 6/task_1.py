
from selenium import webdriver
import time

# Open Chrome browser
driver = webdriver.Chrome()
driver.maximize_window()

try:
    # Website 1: Google
    driver.get("https://www.google.com")
    time.sleep(2)
    driver.save_screenshot("google.png")
    print("Google screenshot saved!")

    # Website 2: Wikipedia
    driver.get("https://www.wikipedia.org")
    time.sleep(2)
    driver.save_screenshot("wikipedia.png")
    print("Wikipedia screenshot saved!")

    # Website 3: YouTube
    driver.get("https://www.youtube.com")
    time.sleep(3)
    driver.save_screenshot("youtube.png")
    print("YouTube screenshot saved!")

finally:
    driver.quit()
