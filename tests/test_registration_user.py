import requests
import pytest
import allure 
from generator import Generator
from url import URL
from data import TestAnswer


class TestRegistration:

    @allure.title('Создание пользователя. Проверка кода и тела ответа')
    def test_create_new_user_success(self):
        with allure.step('Генерация случайных email, password, name'):
            email = Generator().generate_random_email()
            password = Generator().generate_random_password()
            name = Generator().generate_random_name()
    
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
    
        with allure.step('Отправка запроса на создание пользователя'):
            response = requests.post(URL.REGISTRATION, data=payload)

        with allure.step('Проверка ответа'):
            assert response.status_code == 200
            assert response.json()["success"] == TestAnswer.SUCCESS_TEXT


    @allure.title('Создание пользователей с одинаковыми данными. Проверка реагирования системы на ввод одинаковых данных для регистрации')
    def test_create_two_identical_users_error(self,create_user):
        payload = create_user
                
        with allure.step('Отправка запроса на создание второго пользователя с теми же данными'):
            create_second_user = requests.post(URL.REGISTRATION, data=payload)
        with allure.step('Проверка ответа'):
            assert create_second_user.status_code == 403
            assert create_second_user.json()['message'] == TestAnswer.BUSY_USERNAME


    @allure.title('Создание пользователя с незаполненными полями (email, password, name). Использование параметризации')
    @pytest.mark.parametrize('skipped_data', ['email', 'password', 'name'])
    def test_create_user_with_incomplete_data_error(self,skipped_data):

        with allure.step('Генерация случайных email, password, name'):
            email = Generator().generate_random_email()
            password = Generator().generate_random_password()
            name = Generator().generate_random_name()
    
        payload = {
            "email": email,
            "password": password,
            "name": name
        }

        payload[skipped_data] = None
    
        with allure.step('Отправка запросов на создание пользователей с незаполнеными полями. Проверка ответа'):
            response = requests.post(URL.REGISTRATION, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 403
            assert response.json()['message'] == TestAnswer.USER_INCOMPLETE_DATA