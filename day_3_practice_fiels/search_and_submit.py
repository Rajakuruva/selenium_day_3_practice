import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.wikipedia.org')
time.sleep(1)

search_element = driver.find_element(By.ID, "searchInput")
search_element.send_keys('Selenium (software)')
time.sleep(1)

search_button = driver.find_element(By.XPATH, "//button[@type='submit']")
search_button.click()
time.sleep(2)

print("Page title is ", driver.title)

header = driver.find_element(By.TAG_NAME, 'h1')
print("header text is : ", header.text)


driver.quit()