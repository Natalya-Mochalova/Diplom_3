import json
import random
import allure
import requests
from data import UserData


@allure.step("Cоздание заказа")
def create_order_by_api(user_data):
    payload = {
        "email": user_data.get("email"),
        "password": user_data.get("password")
    }
    response = requests.post(UserData.URL_API_LOGIN, headers={"Content-type": "application/json"},
                             data=json.dumps(payload))
    token = response.json()["accessToken"]
    order = requests.post(UserData.URL_API_PLACE_ORDER,
                          headers={"Content-type": "application/json", "Authorization": f'{token}'},
                          data=json.dumps(UserData.order_data))
    number = order.json()["order"]["number"]
    return f'#0{number}'


def generate_new_user_data():
    user_data = {"email": f'love{random.randint(0, 99)}@ya.ru',
                 "password": f'{random.randint(100000, 999999)}',
                 "name": 'Маша'}
    return user_data
