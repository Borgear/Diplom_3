import pytest
import requests
from selenium import webdriver
import urls

@pytest.fixture(params=["chrome", "firefox"]) 
def driver(request): # Драйвер
    browser_name = request.param
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture(scope="session")
def auth_tokens(): # Получение токена авторизации
    payload = {"email": "baryshev_41@gmail.com", "password": "qwerty"}
    response = requests.post(urls.LOGIN_API_URL, json=payload)
    response.raise_for_status()
    return response.json()

@pytest.fixture
def authenticated_driver(driver, auth_tokens): # Авторизация через API для test_order_feed.py 
    access_token = auth_tokens.get('accessToken')
    refresh_token = auth_tokens.get('refreshToken')
    driver.get(urls.MAIN_PAGE_URL)
    driver.execute_script(f"""
        window.localStorage.setItem('accessToken', '{access_token}');
        window.localStorage.setItem('refreshToken', '{refresh_token}');
    """)
    driver.refresh()
    return driver
