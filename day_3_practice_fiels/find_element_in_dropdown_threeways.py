import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get('https://www.wikipedia.org')
time.sleep(1)

dropdown = Select(driver.find_element(By.ID, 'searchLanguage'))
dropdown.select_by_visible_text("English")

time.sleep(1)

dropdown.select_by_value('en')

time.sleep(1)

dropdown.select_by_index(0)
time.sleep(1)

driver.quit()
