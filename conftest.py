import os

import pytest
import requests

from pages.login_page import LoginPage

# адрес API можно поменять через переменную окружения API_URL
API_URL = os.getenv("API_URL", "https://jsonplaceholder.typicode.com")

STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"  # публичный пароль демо-сайта saucedemo.com


@pytest.fixture
def api():
    """HTTP-сессия для API-тестов."""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json; charset=UTF-8"})
    yield session
    session.close()


@pytest.fixture
def api_url():
    return API_URL


@pytest.fixture
def logged_in_page(page):
    """Открывает сайт и входит под стандартным пользователем."""
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(STANDARD_USER, PASSWORD)
    return page
