import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pathlib import Path
import time

os.environ['PATH']  += r'../Downloads/SelDriver/chromedriver-win64/chromedriver-win64/chromedriver.exe'
options = webdriver.ChromeOptions()
options.add_argument("--no-sandbox")
# options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=options)
driver.get("https://lcdtech.info/en/tests/dead.pixel.htm")
driver.implicitly_wait(3)
search_button = driver.find_element(by=By.ID, value="startButton")
search_button.click()
time.sleep(1)

driver.get("https://www.google.com")
google_search = driver.find_element(by=By.CLASS_NAME, value='gLFyf')
google_search.send_keys('screener')
search_web = driver.find_element(by=By.CLASS_NAME, value="gNO89b")
search_web.click()
# time.sleep(300)

capt = driver.find_element(By.CSS_SELECTOR, 'div[role="presentation"]')
time.sleep(100)
# capt.click()
# time.sleep(60)