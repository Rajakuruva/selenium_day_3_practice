import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.wikipedia.org')
time.sleep(1)

search_bar = driver.find_element(By.ID, "searchInput")
search_bar.send_keys("Selenium (software)")
time.sleep(1)

placeholder_text = search_bar.get_attribute("placeholder")
print("Search bar placeholder:", placeholder_text)
