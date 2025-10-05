import allure
from data import *
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop

class BasePage:

    # конструктор класса
    def __init__(self, driver):
        self.driver = driver

    @allure.step('ждем прогрузки элемента')
    def wait_loading_of_element(self, locator):
        return WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))
        
    @allure.step('скролл до элемента')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script('arguments[0].scrollIntoView();', element)

    @allure.step('клик по элементу')
    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step('заполнить элемент')
    def set_element(self, locator, value):
        self.driver.find_element(*locator).send_keys(value)

    @allure.step('вернуть текст элемента')
    def get_text_from_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step('вернуть видимость элемента')
    def check_displayed_element(self, locator):
        return self.driver.find_element(*locator).is_displayed()
    
    @allure.step("подождать видимости элемента")
    def wait_for_element_visible(self, locator):
        WebDriverWait(self.driver, timeout).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step("подождать пока на элемент можно кликнуть")
    def wait_for_element_clickable(self, locator):
        WebDriverWait(self.driver, timeout).until(expected_conditions.element_to_be_clickable(locator))
    
    @allure.step('подождать невидимости элемента')
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, timeout).until(expected_conditions.invisibility_of_element_located(locator))
        WebDriverWait(self.driver, timeout).until(expected_conditions.invisibility_of_element_located(locator)) # обходим моргание оверлея
           
    @allure.step('проверить адрес страницы')
    def check_page_address(self):
        return self.driver.current_url

    @allure.step('перетащить элемент')
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, self.driver.find_element(*source), self.driver.find_element(*target))

