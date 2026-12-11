#用例层
import pytest
from api.user_api import UserApi
from config.config import BASE_URL

@pytest.fixture
def user_api():
    return UserApi()
def test_login_and_headers(user_api):
    r = user_api.login("test","123")
    assert r.status_code == 200
    h = user_api.get_headers()
    assert h.status_code == 200
def test_get_json(user_api):                 #调用断言
    r = user_api.get_json()
    assert r.status_code == 200
    assert "slideshow" in r.json()