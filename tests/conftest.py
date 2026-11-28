import os
import pytest
from dotenv import load_dotenv
from api_clients.product_client import ProductClient

load_dotenv()


@pytest.fixture(scope="session")
def api_client() -> ProductClient:
    base_url = os.getenv("BASE_URL")
    username = os.getenv("TEST_USERNAME")
    password = os.getenv("TEST_PASSWORD")

    client = ProductClient(base_url=base_url)
    client.authenticate(username=username, password=password)
    return client
