import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

# Setup Chrome driver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 1. Open Wikipedia
driver.get("https://www.wikipedia.org")
time.sleep(1)

# 2. Select English from dropdown in 3 ways
dropdown = Select(driver.find_element(By.ID, "searchLanguage"))
dropdown.select_by_visible_text("English")   # Method 1
time.sleep(1)

dropdown.select_by_value("en")               # Method 2
time.sleep(1)

dropdown.select_by_index(0)                  # Method 3 (index starts from 0)
time.sleep(1)

# 3. Enter text into search bar
search_bar = driver.find_element(By.ID, "searchInput")
search_bar.send_keys("Selenium (software)")
time.sleep(1)

# 4. Get placeholder attribute
placeholder_text = search_bar.get_attribute("placeholder")
print("Search bar placeholder:", placeholder_text)

# 5. Click search button
search_button = driver.find_element(By.XPATH, "//button[@type='submit']")
search_button.click()
time.sleep(2)

# 6. Print page title & first heading
print("Page Title:", driver.title)
heading = driver.find_element(By.TAG_NAME, "h1")
print("H1 Heading:", heading.text)

# 7. Navigate back and forward
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)

# Quit browser
driver.quit()
