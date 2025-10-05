from selenium.webdriver.common.by import By

class AuthLocators:
    email = (By.XPATH, '//input[@type="text"]')
    password = (By.XPATH, '//input[@type="password"]')
    login_button = (By.XPATH, '//button[contains(@class, "button_button_type_primary")]')
