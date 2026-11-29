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

'''

2. Multi-Environment Support (QA, Staging)


Step A: Environment ఫైల్స్ క్రియేట్ చేయండి

మీ రూట్ ఫోల్డర్ (api_test_framework/) లో రెండు ఫైల్స్ క్రియేట్ చేయండి (.gitignore లో .env.* అని యాడ్ చేయడం మర్చిపోకండి!):
1. .env.qa

BASE_URL=https://dummyjson.com
TEST_USERNAME=emilys
TEST_PASSWORD=emilyspass

2. .env.staging (ఉదాహరణకు స్టేజింగ్ సర్వర్ కోసం)

BASE_URL=https://dummyjson.com
TEST_USERNAME=michaelw
TEST_PASSWORD=michaelwpass


Step B: tests/conftest.py అప్‌డేట్ చేయండి

Pytest కమాండ్ లైన్ నుండి --env ఆప్షన్ తీసుకుని, దానికి తగిన .env.<env> ఫైల్ లోడ్ చేసేలా pytest_addoption హుక్ యాడ్ చేద్దాం:

import os
import pytest
from dotenv import load_dotenv
from api.product_client import ProductClient


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Environment to run tests against: qa or staging"
    )


@pytest.fixture(scope="session")
def api_client(request) -> ProductClient:
    env = request.config.getoption("--env").lower()
    env_file = f".env.{env}"

    if not os.path.exists(env_file):
        raise FileNotFoundError(f"Environment file '{env_file}' not found!")

    load_dotenv(dotenv_path=env_file, override=True)

    base_url = os.getenv("BASE_URL")
    username = os.getenv("TEST_USERNAME")
    password = os.getenv("TEST_PASSWORD")

    client = ProductClient(base_url=base_url)
    client.authenticate(username=username, password=password)
    return client

 QA evn lo ru cheyeli ante command -> pytest (qa evn default)

stagging evn lo ru cheyeli ante command pytest --env=staging

'''