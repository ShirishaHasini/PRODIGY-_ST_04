
# PRODIGY_ST_04 - Cross-Browser Testing with BrowserStack

## Task Description
Run automated login tests across multiple browsers and devices using BrowserStack Selenium Grid to ensure compatibility.

## Test Environment
**Tool**: Selenium WebDriver + BrowserStack  
**Website Tested**: https://the-internet.herokuapp.com/login  
**Browsers Tested**: 
1. Chrome - Windows 10
2. Firefox - Windows 10  
3. Safari - macOS Monterey
4. Microsoft Edge - Windows 11

## Test Cases

### TC001: Login Test on Chrome
**Browser**: Chrome 120 - Windows 10  
**Result**: Pass ✅  
**Issue**: None  
**Screenshot**: Login successful

### TC002: Login Test on Firefox
**Browser**: Firefox 121 - Windows 10  
**Result**: Pass ✅  
**Issue**: None  
**Screenshot**: Login successful

### TC003: Login Test on Safari
**Browser**: Safari 17 - macOS Monterey  
**Result**: Pass ✅  
**Issue**: None  
**Screenshot**: Login successful

### TC004: Login Test on Edge
**Browser**: Microsoft Edge 120 - Windows 11  
**Result**: Pass ✅  
**Issue**: None  
**Screenshot**: Login successful

## BrowserStack Configuration
```python
from selenium import webdriver

desired_cap = {
 'browser': 'Chrome',
 'browser_version': '120.0',
 'os': 'Windows',
 'os_version': '10',
 'name': 'Login Test',
 'build': 'PRODIGY_ST_04'
}

driver = webdriver.Remote(
 command_executor='https://USERNAME:ACCESS_KEY@hub-cloud.browserstack.com/wd/hub',
 desired_capabilities=desired_cap)
