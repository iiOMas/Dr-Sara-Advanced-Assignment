import os
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Install compatible chromedriver automatically
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
options.add_argument("--headless=new") # Run headless for automation
driver = webdriver.Chrome(service=service, options=options)

try:
    driver.get("https://www.google.com")
    print(f"Page Title: {driver.title}")
finally:
    driver.quit()