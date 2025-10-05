import pytest
import allure
from pages.order_page import *
from pages.main_page import *
from data import *

class TestOrderTracking:
    @allure.title('Проверка увеличения счетчиков заказов при добавлении заказа.')
    @allure.description('Проверяем, что счетчик "Выполнено за все время" и счетчик "Выполнено за сегодня" увеличиваются при создании нового заказа.')
    def test_order_creation_counters(self, login):
        order_page = OrderPage(login)
        main_page = MainPage (login)        
        main_page.click_lenta_button()
        order_page.wait_overlay_hidden()
        order_page.wait_counters_loaded()
        all_time_counter = order_page.get_count_all_time()
        today_counter = order_page.get_count_today()
        main_page.click_constructor_button()
        main_page.add_ingredient(types[0])
        main_page.add_ingredient(types[1])
        main_page.add_ingredient(types[2])
        main_page.click_create_order_button()
        main_page.wait_overlay_hidden()
        main_page.click_close_order_button()
        main_page.wait_order_hidden()
        main_page.click_lenta_button()
        order_page.wait_overlay_hidden()
        order_page.wait_counters_loaded()
        new_all_time_counter = order_page.get_count_all_time()
        new_today_counter = order_page.get_count_today()
        assert all_time_counter < new_all_time_counter
        assert today_counter < new_today_counter

    @allure.title('Проверка появления номера заказа в разделе "В работе".')
    @allure.description('Проверяем, что заказ появился в ленте в разделе "В работе" при создании нового заказа.')
    def test_order_creation_tracking(self, login):
        order_page = OrderPage(login)
        main_page = MainPage (login)        
        main_page.add_ingredient(types[0])
        main_page.add_ingredient(types[1])
        main_page.add_ingredient(types[2])
        main_page.click_create_order_button()
        main_page.wait_overlay_hidden()
        main_page.wait_overlay_hidden()
        order_number = main_page.get_order_number()
        main_page.click_close_order_button()
        main_page.wait_order_hidden()
        main_page.click_lenta_button()
        order_page.wait_overlay_hidden()
        order_page.wait_counters_loaded()
        assert order_page.check_order_in_progress(order_number)
