import requests
from .common import BaseHelper
from data.user import UserAPIData


class UserHelper(BaseHelper):

    # Регистрация пользователя
    def register_via_api(self, data):
        method, url = UserAPIData.USER_CREATE_URL
        return requests.request(method=method, url=url, json=data)

    # Создание тестовых данных пользователя
    def generate_user_create_data(self, keys=None):
        name = self.generate_random_string(23)
        password = self.generate_random_string(23)
        email = f"{self.generate_random_string(15)}@{self.generate_random_string(15)}.notexists.com"

        full_data = {"name": name, "password": password, "email": email}

        if keys is None:
            return full_data

        return {k: full_data[k] for k in keys if k in full_data}

    # Получение данных нового тестового пользователя
    def data_random_new_user_account(self, keys=None):
        user_data = self.generate_user_create_data(keys=keys)
        response = self.register_via_api(user_data)
        if response.status_code == 200:
            return user_data
        else:
            raise Exception(f"Не удалось создать пользователя. Статус: {response.status_code}")