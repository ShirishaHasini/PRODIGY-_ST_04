from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# BrowserStack credentials - nuvvu BrowserStack account nunchi teesukovali
USERNAME = 'YOUR_BROWSERSTACK_USERNAME'
ACCESS_KEY = 'YOUR_BROWSERSTACK_ACCESS_KEY'

def run_test_on_browser(browser_name, browser_version, os, os_version):
    desired_cap = {
        'browser': browser_name,
        'browser_version': browser_version,
        'os': os,
        'os_version': os_version,
        'name': f'Login Test on {browser_name}',
        'build': 'PRODIGY_ST_04'
    }
    
    url = f"https://{USERNAME}:{ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub"
    driver = webdriver.Remote(url, desired_cap)
    
    try:
        driver.get("https://the-internet.herokuapp.com/login")
        time.sleep(2)
        
        # Valid Login Test
        driver.find_element(By.ID, "username").send_keys("tomsmith")
        driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
        driver.find_element(By.CLASS_NAME, "radius").click()
        time.sleep(2)
        
        assert "You logged into a secure area!" in driver.find_element(By.ID, "flash").text
        print(f"TC001: Login Test on {browser_name} - PASSED ✅")
        
    except Exception as e:
        print(f"Test failed on {browser_name}: {e}")
    
    finally:
        driver.quit()

# 4 browsers lo test run
run_test_on_browser('Chrome', '120.0', 'Windows', '10')
run_test_on_browser('Firefox', '121.0', 'Windows', '10')
run_test_on
