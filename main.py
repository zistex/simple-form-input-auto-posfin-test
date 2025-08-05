from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")

driver.implicitly_wait(5)

try:
    popup_close = driver.find_element(By.ID, "exit-popup-close")
    popup_close.click()
except:
    pass

input_a = driver.find_element(By.ID, "sum1")
input_b = driver.find_element(By.ID, "sum2")

input_a.send_keys("10")
input_b.send_keys("25")
driver.find_element(By.XPATH, "//button[normalize-space()='Get Sum']").click()

time.sleep(3)
driver.quit()
