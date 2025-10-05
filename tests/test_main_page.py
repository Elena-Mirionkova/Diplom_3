from pages.main_page import *
import pytest
import allure
from data import *

class TestMainPageNavigation:

    @allure.title('Проверка перехода по клику на "Конструктор"')
    @allure.description('Проверяем, что при клике на "Конструктор" происходит переход на главную страницу')
    def test_transition_click_constructor(self, login):
        main_page = MainPage(login)
        main_page.click_lenta_button()
        main_page.click_constructor_button()
        assert main_page.check_on_main_page()

    @allure.title('Проверка перехода по клику на раздел "Лента заказов"')
    @allure.description('Проверяем, что при клике на "Ленту заказов" происходит переход на страницу с лентой заказов')
    def test_transition_click_lenta(self, login):
        main_page = MainPage(login)
        main_page.click_lenta_button()
        assert main_page.check_on_order_page()

class TestMainPagePopUpWindow:

    @allure.title('Проверка появления окна с деталями при клике на ингредиент')
    @allure.description('Проверяем, что при клике на ингредиент происходит появление окна с деталями')
    @pytest.mark.parametrize('type', types)
    def test_open_ingredient_details(self, login, type):
        main_page = MainPage(login)
        main_page.click_ingredient(type)
        assert main_page.check_details_displayed()

    @allure.title('Проверка закрытия окна с деталями при клике на крестик')
    @allure.description('Проверяем, что при клике на крестик закрывается окно с деталями')
    @pytest.mark.parametrize('type', types)
    def test_close_ingredient_details(self, login, type):
        main_page = MainPage(login)
        main_page.click_ingredient(type)
        main_page.click_close_ingredient_button()
        assert main_page.check_details_hidden()

    @allure.title('Проверка закрытия окна с номером заказа при клике на крестик')
    @allure.description('Проверяем, что при клике на крестик закрывается окно с номером заказа')
    def test_close_order_number(self, login):
        main_page = MainPage(login)
        main_page.add_ingredient(types[0])
        main_page.click_create_order_button()
        main_page.wait_overlay_hidden()
        main_page.click_close_order_button()
        main_page.wait_order_hidden()
        assert main_page.check_order_hidden()

class TestMainPageCounters:

    @allure.title('Проверка счетчика при добавлении одного ингредиента')
    @allure.description('Проверяем, что для булок изменяется с 0 на 2, а для соуса и начинки с 0 на 1')
    @pytest.mark.parametrize('type', types)
    def test_check_ingredient_counter_1(self, login, type):
        main_page = MainPage(login)
        counter = main_page.check_ingredient_counter(type)
        main_page.add_ingredient(type)
        counter_new = main_page.check_ingredient_counter(type)
        if type == types[0]:
            assert counter == '0' and counter_new == '2'
        else:
            assert counter == '0' and counter_new == '1'

    @allure.title('Проверка счетчика при добавлении еще одного ингредиента')
    @allure.description('Проверяем, что для булок не изменяется 2, а для соуса и начинки с 1 на 2')
    @pytest.mark.parametrize('type', types)
    def test_check_ingredient_counter_2(self, login, type):
        main_page = MainPage(login)
        main_page.add_ingredient(type)
        counter = main_page.check_ingredient_counter(type)
        main_page.add_ingredient(type)
        counter_new = main_page.check_ingredient_counter(type)
        if type == types[0]:
            assert counter == '2' and counter_new == '2'
        else:
            assert counter == '1' and counter_new == '2'
            