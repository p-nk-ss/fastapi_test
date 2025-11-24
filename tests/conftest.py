import os

import dotenv
import pytest

@pytest.fixture(scope="session", autouse=True)
def load_env():
    dotenv.load_dotenv()

@pytest.fixture(scope="session")
def app_url():
    return os.getenv("APP_URL")


