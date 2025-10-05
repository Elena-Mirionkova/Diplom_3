import allure
from pages.base_page import *
from data import *
from locators.order_page_locators import *
from locators.main_page_locators import *

class OrderPage(BasePage):

    @allure.step('Ожидание закрытия оверлея')
    def wait_overlay_hidden(self):
        self.wait_for_element_hide(OrderPageLocators.window_overlay)

    @allure.step('Ожидание загрузки счетчиков')
    def wait_counters_loaded(self):
        self.wait_loading_of_element(OrderPageLocators.all_time_counter)
        self.wait_loading_of_element(OrderPageLocators.today_counter)

    @allure.step('Прочитать Количество выполнено за все время')
    def get_count_all_time(self):
        return self.get_text_from_element(OrderPageLocators.all_time_counter)
        
    @allure.step('Прочитать Количество выполнено за сегодня')
    def get_count_today(self):
        return self.get_text_from_element(OrderPageLocators.today_counter)
    
    @allure.step('Проверка, что Заказ в работе')
    def check_order_in_progress(self, order_number):
        self.wait_loading_of_element(OrderPageLocators.order_in_progress(order_number))
        return self.check_displayed_element(OrderPageLocators.order_in_progress(order_number))
    
    
    
    

