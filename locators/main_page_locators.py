from selenium.webdriver.common.by import By

class MainPageLocators:
    # локатор кнопки Войти в аккаунт
    login_button = (By.XPATH, '//button[contains(@class, "button_button_type_primary")]')
    # локатор кнопки Оформить заказ
    create_order_button = (By.XPATH, '//button[contains(text(), "Оформить")]')
    # локатор кнопки Конструктор
    constructor_button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/"]')
    # локатор кнопки Лента заказов
    lenta_button = (By.XPATH, '//a[contains(@class, "AppHeader_header__link") and @href = "/feed"]')
    # локатор Булки
    bulka = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6c"]')
    # локатор счетчика Булки
    bulka_counter = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa6c"]/div[contains(@class,"counter")]/p[contains(@class,"counter")]')
    # локатор Соуса
    sous = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa75"]')
    # локатор счетчика Соуса
    sous_counter = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa75"]/div[contains(@class,"counter")]/p[contains(@class,"counter")]')
    # локатор Начинки
    filling = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa70"]')
    # локатор счетчика Начинки
    filling_counter = (By.XPATH, '//a[@href="/ingredient/61c0c5a71d1f82001bdaaa70"]/div[contains(@class,"counter")]/p[contains(@class,"counter")]')
    # локатор Бургера
    burger = (By.XPATH, '//ul[@class="BurgerConstructor_basket__list__l9dp_"]/parent::section')
    # локатор надписи Детали ингредиента
    ingredient_details = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]')
    # локатор кнопки Закрыть окно "Детали ингредиента"
    ingredient_close_button = (By.XPATH, '//h2[contains(@class,"text_type_main-large")]/parent::div/parent::div/button[contains(@class, "close")]')

    # оверлей создания заказа
    order_overlay = (By.XPATH, '//img[contains(@class, "loading")]/parent::div')
    # номер заказа
    order_number = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]')
    # локатор кнопки Закрыть окно "Заказ"
    order_close_button = (By.XPATH, '//h2[contains(@class,"text_type_digits-large")]/parent::div/parent::div/button[contains(@class, "close")]')