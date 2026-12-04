
from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(2)

title_before = driver.title
print("Title Before Refresh:", title_before)

driver.refresh()
time.sleep(2)

title_after = driver.title
print("Title After Refresh:", title_after)

if title_before == title_after:
    print("The page title remained the same after refresh.")
else:
    print("The page title changed after refresh.")

driver.quit()
