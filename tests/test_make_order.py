import requests
import pytest
import allure 
from generator import Generator
from url import URL
from data import TestAnswer, TestData


class TestMakeOrder:

    @allure.title('Создание заказа с авторизацией и с ингредиентами. Проверка тела ответа')
    def test_make_order_with_auth_and_hash_success(self,create_user, ingredient_hash):
        
        payload = {"ingredients": [ingredient_hash]}
        headers = {"accessToken": create_user["accessToken"]}

        with allure.step('Запрос на создание заказа'):
            response = requests.post(URL.ORDER, data=payload, headers=headers)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200
            assert response.json()["success"] == TestAnswer.SUCCESS_TEXT


    @allure.title('Создание заказа с авторизацией и без ингредиентов. Проверка тела ответа')
    def test_make_order_with_auth_without_hash_error(self,create_user):
           
        payload = {"ingredients": []}
        headers = {"accessToken": create_user["accessToken"]}
   
        with allure.step('Запрос на создание заказа'):
            response = requests.post(URL.ORDER, data=payload, headers=headers)
        with allure.step('Проверка ответа'):
            assert response.status_code == 400
            assert response.json()["message"] == TestAnswer.ORDER_WITHOUT_INGREDIENTS


    @allure.title('Создание заказа без авторизации и с ингредиентами. Проверка тела ответа')
    def test_make_order_without_auth_and_with_hash_success(self, ingredient_hash):
            
            payload = {"ingredients": [ingredient_hash]}
    
            with allure.step('Запрос на создание заказа'):
                response = requests.post(URL.ORDER, data=payload)
            with allure.step('Проверка ответа'):
                assert response.status_code == 200
                assert response.json()["success"] == TestAnswer.SUCCESS_TEXT


    @allure.title('Создание заказа без авторизации и без ингредиентов. Проверка тела ответа')
    def test_make_order_without_auth_without_hash_error(self):
               
        payload = {"ingredients": []}
       
        with allure.step('Запрос на создание заказа'):
            response = requests.post(URL.ORDER, data=payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 400
            assert response.json()["message"] == TestAnswer.ORDER_WITHOUT_INGREDIENTS


    @allure.title('Создание заказа с невалидным хэшем ингредиента. Проверка тела ответа')
    def test_make_order_with_invalid_hash_error(self,create_user):
               
        payload = {"ingredients": [TestData.invalid_hash]}
        headers = {"accessToken": create_user["accessToken"]}
       
        with allure.step('Запрос на создание заказа'):
            response = requests.post(URL.ORDER, data=payload, headers=headers)
        with allure.step('Проверка ответа'):
            assert response.status_code == 500