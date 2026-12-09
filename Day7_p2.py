import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture                                  #添fixture夹具
def session():                                   #添session函数
    s = requests.Session()
    yield s
    s.close()


data = [
    (1, "Leanne"),
    (2, "Ervin"),
]

@pytest.mark.parametrize("user_id, expected", data)
def test_get_user(session,user_id, expected):      #⑥函数收参，对应⑤的引号参数，添参数session
    r = session.get(f"{BASE_URL}/users/{user_id}")                 #⑦发请求 ,改请求为session
    assert r.status_code == 200
    assert expected in r.json()["name"]