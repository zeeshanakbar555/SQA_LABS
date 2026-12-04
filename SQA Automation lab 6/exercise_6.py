
from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.google.com")
time.sleep(2)

print("First Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
time.sleep(2)

print("\nSecond Website:")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
time.sleep(2)

print("\nAfter Back:")
print("Current Title:", driver.title)

driver.forward()
time.sleep(2)

print("\nAfter Forward:")
print("Current Title:", driver.title)


driver.refresh()
time.sleep(2)

print("\nAfter Refresh:")
print("Current Title:", driver.title)

driver.quit()
