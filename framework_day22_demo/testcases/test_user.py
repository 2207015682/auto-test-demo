#用例层(只写业务逻辑+断言)
import pytest
from conftest import load_json

@pytest.mark.parametrize(
    "user,pwd,expect_code",
    [
        (d["user"],d["pwd"],d["expect_code"]) for d in load_json("login_data_day23.json")
    # ("test","123",200),           #正常
    # ("","123",200),               #空用户名（httpbin照返200，只是演示机制）
    # ("admin","wrong",200),        #错密码
])
def test_login_multi(user,pwd,expect_code,user_api):
    r = user_api.login(user,pwd)
    assert r.status_code == expect_code

def test_login_and_headers(user_api):
    r = user_api.login("test","123")
    assert r.status_code == 200
    h = user_api.get_headers()
    assert h.status_code == 200
def test_get_json(user_api):                 #调用断言
    r = user_api.get_json()
    assert r.status_code == 200
    assert "slideshow" in r.json()