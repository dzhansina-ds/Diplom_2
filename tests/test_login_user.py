import requests
import pytest
import allure 
from generator import Generator
from url import URL
from data import TestAnswer, TestData


class TestLogin:

    @allure.title('Логин пользователя. Успешная авторизация с валидными данными. Проверка тела ответа')
    def test_login_user_success(self,create_user):
        payload = create_user
        with allure.step('Запрос на авторизацию пользователя'):
            response = requests.post(URL.LOGIN, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200
            assert response.json()["success"] == TestAnswer.SUCCESS_TEXT


    @allure.title('Логин пользователя. Валидный email, невалидный password')
    def test_login_user_with_invalid_password_error(self,create_user):

        payload = {
        "email": create_user['email'],
        "password": TestData.invalid_password
    }
        with allure.step('Отправка запроса на авторизацию пользователя с невалидным password'):
            response = requests.post(URL.LOGIN, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 401
            assert response.json()["message"] == TestAnswer.USER_INVALID_DATA


    @allure.title('Логин пользователя. Невалидный email, валидный password')
    def test_login_user_with_invalid_email_error(self,create_user):
            
        payload = {
        "email": TestData.invalid_email,
        "password": create_user['password'],
    }
        with allure.step('Отправка запроса на авторизацию пользователя с невалидным email'):
            response = requests.post(URL.LOGIN, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 401
            assert response.json()["message"] == TestAnswer.USER_INVALID_DATA


    @allure.title('Логин пользователя. Невалидные данные')
    def test_login_user_with_invalid_data_error(self):
            
        payload = {
        "email": TestData.invalid_email,
        "password": TestData.invalid_password
    }
        with allure.step('Отправка запроса на авторизацию пользователя с невалидными данными'):
            response = requests.post(URL.LOGIN, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 401
            assert response.json()["message"] == TestAnswer.USER_INVALID_DATA
