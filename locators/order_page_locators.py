from selenium.webdriver.common.by import By

class OrderPageLocators:
    # локатор окна Ленты заказаов
    order_feed = (By.XPATH, '//main/div[@class="OrderFeed_orderFeed__2RO_j"]')
    # локатор счетчика За все время
    all_time_counter = (By.XPATH, '//p[contains(text(), "за все время")]/parent::div/p[contains(@class, "text_type_digits")]')
    # локатор счетчика За сегодня
    today_counter = (By.XPATH, '//p[contains(text(), "за сегодня")]/parent::div/p[contains(@class, "text_type_digits")]')
    # локатор оверлея окна
    window_overlay = (By.XPATH, '//img[contains(@class, "loading")]/parent::div/div[contains(@class, "overlay")]')
    # локатор Заказа в работе
    @staticmethod
    def order_in_progress(order_number):
        s = f'//ul[contains(@class,"orderListReady")]/li[contains(text()[2], "{order_number}")]'
        locator = (By.XPATH, s)
        return locator

   
   
   