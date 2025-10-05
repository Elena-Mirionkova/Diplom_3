from selenium.webdriver.common.by import By
from data import *

class MainPageLocators:
    # локатор кнопки Войти в аккаунт
    login_button = (By.XPATH, '//button[contains(@class, "button_button_type_primary")]')
    # локатор кнопки Оформить заказ
    create_order_button = (By.XPATH, '//button[contains(text(), "Оформить")]')
    # локатор кнопки Конструктор
    constructor_button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/"]')
    # локатор кнопки Лента заказов
    lenta_button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/feed"]')
    # локатор Бургера
    burger = (By.XPATH, '//ul[@class="BurgerConstructor_basket__list__l9dp_"]/parent::section')
    # локатор надписи Детали ингредиента
    ingredient_details = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]')
    # локатор кнопки Закрыть окно "Детали ингредиента"
    ingredient_close_button = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]/parent::div/parent::div/button[contains(@class, "close")]')

    # локатор Ингредиента
    @staticmethod
    def ingredient(id):
        ingredient = (By.XPATH, f'//a[@href="/ingredient/{i_hash[id]}"]')
        return ingredient
    
    # локатор счетчика Ингредиента
    @staticmethod
    def ingredient_counter(id):
        counter = (By.XPATH, f'//a[@href="/ingredient/{i_hash[id]}"]/div[contains(@class,"counter")]/p[contains(@class,"counter")]')
        return counter

    # оверлей создания заказа
    order_overlay = (By.XPATH, '//img[contains(@class, "loading")]/parent::div')
    # номер заказа
    order_number = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]')
    # локатор кнопки Закрыть окно "Заказ"
    order_close_button = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]/parent::div/parent::div/button[contains(@class, "close")]')