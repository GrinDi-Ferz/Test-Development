import unittest
import requests
from uuid import uuid4

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

def create_folder(path: str, headers: dict) -> requests.Response:
    params = {'path': path}
    return requests.put(BASE_URL, headers=headers, params=params)

def delete_folder(path: str, headers: dict) -> requests.Response:
    params = {'path': path, 'permanently': 'true'}
    return requests.delete(BASE_URL, headers=headers, params=params)

class TestYandexDiskAPI(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        token = 'y0__xCU_v_ABRjblgMg2vPdqBNSb1NNTnunKq52Zn32Yfa3DKzH6w'
        if not token:
            raise unittest.SkipTest("Переменная среды YANDEX_TOKEN не установлена")
        cls.headers = {'Authorization': f'OAuth {token}'}
        cls.test_folder = f"test-folder-{uuid4()}"

    def test_create_folder_success(self):# Создаём папку с уникальным именем
        response = create_folder(f"disk:/{self.test_folder}", self.headers)
        self.assertIn(response.status_code, [201, 409],f"Unexpected status: {response.status_code}, "f"body: {response.text}")

    def test_create_folder_unauthorized(self):# Передаем неверный токен - ожидаем 401
        bad_headers = {'Authorization': 'OAuth invalid_token'}
        response = create_folder(f"disk:/fake-folder", bad_headers)
        self.assertEqual(response.status_code, 401)

    def test_delete_folder_success(self):# Удаляем папку, если она была создана
        create_folder(f"disk:/{self.test_folder}", self.headers)

        response = delete_folder(f"disk:/{self.test_folder}", self.headers)
        self.assertIn(response.status_code, [204, 404], f"Unexpected status: {response.status_code}")

    def test_delete_folder_unauthorized(self):
        bad_headers = {'Authorization': 'OAuth invalid_token'}
        response = delete_folder(f"disk:/fake-folder", bad_headers)
        self.assertEqual(response.status_code, 401)

if __name__ == "__main__":
    unittest.main()