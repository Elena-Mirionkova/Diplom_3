import allure
from locators.auth_locators import *
from pages.base_page import *

class AuthPage(BasePage):

    @allure.step("Выполняем логин")
    def auth(self, email, password):
        self.set_element(AuthLocators.email, email)
        self.set_element(AuthLocators.password, password)
        self.click_on_element(AuthLocators.login_button)
