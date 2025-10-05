import json
import allure
import pytest
import requests
from selenium import webdriver
from data import UserData
from helper import generate_new_user_data, create_order_by_api
from selenium.webdriver import ChromeOptions, FirefoxOptions


def pytest_addoption(parser):
    parser.addoption('--browser', default='chrome', help="Choose browser: chrome or firefox")
    parser.addoption('--headless', default='false', help='headless options: "true" or "false"')

@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser = request.param
    headless = request.config.getoption('--headless')  # получаем значение headless здесь

    if browser == 'firefox':
        firefox_options = FirefoxOptions()  # правильно FirefoxOptions
        if headless == 'true':
            firefox_options.add_argument('--headless')
        firefox_options.add_argument('--ignore-certificate-errors')
        firefox_options.add_argument("--start-maximized")
        driver = webdriver.Firefox(options=firefox_options)
    elif browser == 'chrome':
        chrome_options = ChromeOptions()  # правильно ChromeOptions
        if headless == 'true':
            chrome_options.add_argument('--headless')
        chrome_options.add_argument('--ignore-certificate-errors')
        chrome_options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        raise pytest.UsageError("--browser_name should be chrome or firefox")
    
    driver.get(UserData.URL)
    yield driver
    driver.quit()

@pytest.fixture(scope='function')
def register_new_user():
    user_data = generate_new_user_data()
    response = requests.post(UserData.URL_API_REGISTER, headers={"Content-type": "application/json"},
                             data=json.dumps(user_data))
    token = response.json()["accessToken"]
    yield user_data
    requests.delete(UserData.URL_API_USER, headers={"Authorization": f'{token}'})

@pytest.fixture(scope='function')
def create_order(register_new_user):
    user_data = register_new_user
    number = create_order_by_api(user_data)

    return user_data, number
