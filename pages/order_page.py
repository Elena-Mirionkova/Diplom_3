import allure
from pages.base_page import *
from data import *
from locators.order_page_locators import *
from locators.main_page_locators import *

class OrderPage(BasePage):

    @allure.step('Ожидание закрытия оверлея')
    def wait_overlay_hidden(self):
        self.wait_for_element_hide(OrderPageLocators.window_overlay)

    @allure.step('Ожидание загрузки счетчика')
    def wait_counters_loaded(self, counter_type):
        self.wait_loading_of_element(OrderPageLocators.order_counter[counter_type])

    @allure.step('Прочитать Количество выполненных заказов')
    def get_counter(self, counter_type):
        return self.get_text_from_element(OrderPageLocators.order_counter[counter_type])
        
    
    @allure.step('Проверка, что Заказ в работе')
    def check_order_in_progress(self, order_number):
        self.wait_loading_of_element(OrderPageLocators.order_in_progress(order_number))
        return self.check_displayed_element(OrderPageLocators.order_in_progress(order_number))
    
    
    
    

