import pytest
from selenium import webdriver
from pages.auth_page import *
from data import *
from urls import *
from locators.main_page_locators import *

@pytest.fixture(params=["Chrome", "Firefox"])
def driver(request):
    if request.param == "Chrome":
        driver = webdriver.Chrome()
        driver.maximize_window()
    elif request.param == "Firefox":
        driver = webdriver.Firefox()
        driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture()
def login(driver):
    driver.get(f'{Urls.main_page_url}{Urls.login}')
    auth_page = AuthPage(driver)
    auth_page.auth(Credentials.email, Credentials.password)
    auth_page.wait_loading_of_element(MainPageLocators.burger)
    return driver