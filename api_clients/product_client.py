import requests
from api_clients.base_client import BaseClient


class ProductClient(BaseClient):
    def authenticate(self, username: str, password: str) -> None:
        response = self.post("/auth/login", json={"username": username, "password": password})
        response.raise_for_status() # if error came like 401, 404, 403 and 500 execution stops here
        token = response.json()["accessToken"]
        # Attach standard Bearer token to the session
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def create_product(self, payload: dict) -> requests.Response:
        return self.post("/products/add", json=payload)

    def get_product(self, product_id: int) -> requests.Response:
        return self.get(f"/products/{product_id}")

    def update_product(self, product_id: int, payload: dict) -> requests.Response:
        return self.put(f"/products/{product_id}", json=payload)

    def delete_product(self, product_id: int) -> requests.Response:
        return self.delete(f"/products/{product_id}")
