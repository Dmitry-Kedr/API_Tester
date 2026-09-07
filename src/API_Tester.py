import requests

class ApiClient:#можно добавлять другие атрибуты класса и другие методы для тестирования других запросов в API: PUT, PATCH и т.д.
    def __init__(self, base_url, id):
        self.base_url = base_url #базовый URL
        self.id = id #id элемента в системе

    def test_post(self, json_data):  # метод для тестирования POST-запроса
        url = f"{self.base_url}"
        try:
            response = requests.post(url, json=json_data, timeout=10)
            print("--- POST ---")
            print(f"URL: {response.url}")
            print(f"Status: {response.status_code}")
            print("Headers:", dict(response.headers))
            print("Body:", response.json())
            return True
        except requests.exceptions.RequestException as e:
            print(f"POST error: {e}")
            return False


    def test_get(self):  # метод для тестирования GET-запроса
        url = f"{self.base_url}/{self.id}"
        try:
            response = requests.get(url, timeout=10)
            print("--- GET ---")
            print(f"URL: {response.url}")
            print(f"Status: {response.status_code}")
            print("Headers:", dict(response.headers))
            print("Body:", response.json())
            return True
        except requests.exceptions.RequestException as e:
            print(f"GET error: {e}")
            return False


    def test_delete(self):  # метод для тестирования DELETE-запроса
        url = f"{self.base_url}/{self.id}"
        try:
            response = requests.delete(url, timeout=10)
            print("--- DELETE ---")
            print(f"URL: {response.url}")
            print(f"Status: {response.status_code}")
            print("Headers:", dict(response.headers))
            print("Body:", response.json())
            return False
        except requests.exceptions.RequestException as e:
            print(f"DELETE error: {e}")
            return True


if __name__ == "__main__":
    PATH_FILE_JSON = file = None
    post_return = get_return = delete_return = False
    Id = json_data = stop_test = test_num = None
    stop = True

    BASE_URL = "http://любой_ip/api"# ваш базовый URL

    while(stop == True):
        test_num = input("\nНомер тестируемого запроса:\n\n 1 - POST\n\n 2 - GET \n\n 3 - DELETE\n\n 4 - Выйти из программы\n\n>>> ")

        match test_num:
            #POST
            case "1":
                print("\n\n--- Тестирование POST ---\n")#можно добавить свои параметры
                Param_1 = input("Введите Param_1: ")
                Param_2 = input("Введите Param_2: ")
                Param_so_on = input("Введите Param_so_on: ")               
                print("\n")
                post_return = ApiClient(BASE_URL, workerId)
                post_return.test_post(json_data={"param_1": Param_1, "param_2": Param_2, "param_so_on": Param_so_on})#вызов метода для тестирования POST-запроса (можно добавить свои параметры)

            # GET
            case "2":
                workerId = input("\n\n--- Тестирование GET ---\nВведите  Id: ")
                print("\n")
                get_return = ApiClient(BASE_URL, Id)
                get_return.test_get()  # вызов метода для тестирования GET-запроса

            # DELETE
            case "3":
                workerId = input("\n\n--- Тестирование DELETE ---\nВведите  Id: ")
                print("\n")
                delete_return = ApiClient(BASE_URL, Id)
                delete_return.test_delete()#вызов метода для тестирования DELETE-запроса

            case _:
                stop = False