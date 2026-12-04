
from selenium import webdriver

import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
time.sleep(2)
print("Website 1:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
time.sleep(2)
print("\nWebsite 2:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.github.com")
time.sleep(2)
print("\nWebsite 3:")
print("Title:", driver.title)
print("URL:", driver.current_url)


driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("\nAfter going back twice:")
print("Current Page Title:", driver.title)


driver.forward()
time.sleep(2)

print("\nAfter going forward once:")
print("Current Page Title:", driver.title)

driver.quit()