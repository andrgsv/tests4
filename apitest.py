import requests
import json

# базовый класс, я скопировал из репозитория и чуть подправил
class BaseAPI:
    def __init__(self, url = "https://petstore.swagger.io/v2"):
        self.base_url = url
        self.s = requests.Session()  # сессия чтоб куки хранить

    def do_request(self, method, path, **kwargs):
        full_url = self.base_url + path
        resp = self.s.request(method, full_url, **kwargs)
        
        # выводим что получилось, чтоб видно было
        print(f"\n{method.upper()} {full_url}")
        print("Статус:", resp.status_code)
        try:
            print(json.dumps(resp.json(), indent=4, ensure_ascii=False))
        except:
            print(resp.text)
        return resp

    def get(self, path, **kwargs):
        return self.do_request("get", path, **kwargs)

    def post(self, path, **kwargs):
        return self.do_request("post", path, **kwargs)

    def put(self, path, **kwargs):
        return self.do_request("put", path, **kwargs)

    def delete(self, path, **kwargs):
        return self.do_request("delete", path, **kwargs)


# класс для юзеров (4 запроса)
class UserAPI(BaseAPI):
    def create_user(self, data):
        return self.post("/user", json=data)

    def get_user_by_name(self, name):
        return self.get(f"/user/{name}")

    def update_user(self, name, new_data):
        return self.put(f"/user/{name}", json=new_data)

    def delete_user(self, name):
        return self.delete(f"/user/{name}")


# класс для магазина (4 запроса)
class StoreAPI(BaseAPI):
    def create_order(self, order):
        return self.post("/store/order", json=order)

    def find_order(self, order_id):
        return self.get(f"/store/order/{order_id}")

    def delete_order(self, order_id):
        return self.delete(f"/store/order/{order_id}")

    def get_inventory(self):
        return self.get("/store/inventory")


# тут проверяем что всё работает
if __name__ == "__main__":
    user = UserAPI()
    store = StoreAPI()

    # данные для тестового юзера (рандомные)
    my_user = {
        "id": 666777,
        "username": "student_test_2025",
        "firstName": "Студент",
        "lastName": "Тестовый",
        "email": "student@mail.ru",
        "password": "12345678",
        "phone": "+79991234567",
        "userStatus": 0
    }

    print("=== Создаю юзера ===")
    user.create_user(my_user)

    print("\n=== Смотрю юзера ===")
    user.get_user_by_name("student_test_2025")

    print("\n=== Меняю имя юзера ===")
    my_user["firstName"] = "НовыйСтудент"  # поменял только имя
    user.update_user("student_test_2025", my_user)

    print("\n=== Удаляю юзера ===")
    user.delete_user("student_test_2025")

    # заказ в магазине
    my_order = {
        "id": 12345,
        "petId": 55,
        "quantity": 3,
        "shipDate": "2025-12-31T23:59:59.999Z",
        "status": "placed",
        "complete": False
    }

    print("\n=== Создаю заказ ===")
    store.create_order(my_order)

    print("\n=== Смотрю заказ ===")
    store.find_order(12345)

    print("\n=== Смотрю инвентарь ===")
    store.get_inventory()

    print("\n=== Удаляю заказ ===")
    store.delete_order(12345)