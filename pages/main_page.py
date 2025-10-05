import allure
from pages.base_page import *
from data import *
from locators.main_page_locators import *
from urls import *

class MainPage(BasePage):

    @allure.step('Клик на кнопку Конструктор')
    def click_constructor_button(self):
        self.click_on_element(MainPageLocators.constructor_button)

    @allure.step('Проверка нахождения на главной странице')
    def check_on_main_page(self):
        return self.check_page_address() == Urls.main_page_url

    @allure.step('Клик на кнопку Лента заказов')
    def click_lenta_button(self):
        self.click_on_element(MainPageLocators.lenta_button)

    @allure.step('Проверка нахождения на странице заказов')
    def check_on_order_page(self):
        return self.check_page_address() == Urls.main_page_url + Urls.orders

    @allure.step('Клик на ингредиент {type}')
    def click_ingredient(self, type):
        self.click_on_element(MainPageLocators.ingredient(type))
    
    @allure.step('Проверка показа окна с деталями')
    def check_details_displayed(self):
        self.wait_for_element_visible(MainPageLocators.ingredient_details)
        return self.check_displayed_element(MainPageLocators.ingredient_details)
    
    @allure.step('Клик на кнопку Закрыть окно с деталями')
    def click_close_ingredient_button(self):
        self.wait_for_element_clickable(MainPageLocators.ingredient_close_button)
        self.click_on_element(MainPageLocators.ingredient_close_button)
    
    @allure.step('Проверка закрытия окна с деталями')
    def check_details_hidden(self):
        self.wait_for_element_hide(MainPageLocators.ingredient_details)
        return not self.check_displayed_element(MainPageLocators.ingredient_details)
    
    @allure.step('Добавить Ингредиент {type} в бургер')
    def add_ingredient(self, type):
        self.wait_for_element_visible(MainPageLocators.ingredient(type))
        self.drag_and_drop_element(MainPageLocators.ingredient(type), MainPageLocators.burger)
  
    @allure.step('Проверить счетчик ингредиента {type}')
    def check_ingredient_counter(self, type):
        counter = self.get_text_from_element(MainPageLocators.ingredient_counter(type))
        return counter
    
    @allure.step('Клик на кнопку Создать заказ')
    def click_create_order_button(self):
        self.click_on_element(MainPageLocators.create_order_button)

    @allure.step('Дождаться скрытия оверлея')
    def wait_overlay_hidden(self):
        self.wait_for_element_hide(MainPageLocators.order_overlay)

    @allure.step('Прочитать номер заказа')
    def get_order_number(self):
        return self.get_text_from_element(MainPageLocators.order_number)

    @allure.step('Закрыть окно создания заказа')
    def click_close_order_button(self):
        self.wait_for_element_clickable(MainPageLocators.order_close_button)
        self.click_on_element(MainPageLocators.order_close_button)

    @allure.step('Дождаться закрытия окна заказа')
    def wait_order_hidden(self):
        self.wait_for_element_hide(MainPageLocators.order_number)

    @allure.step('Проверка закрытия окна создания заказа')
    def check_order_hidden(self):
        return not self.check_displayed_element(MainPageLocators.order_number)

