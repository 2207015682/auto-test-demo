#公共fixture
import pytest
from api.user_api import UserApi

@pytest.fixture
def user_api():
    return UserApi()