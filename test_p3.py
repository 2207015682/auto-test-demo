import pytest
import requests
import json                                         #添加
import os                                           #添加

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture
def session():
    s = requests.Session()
    yield s
    s.close()

def load_data():                                   #添加读文件函数
    path = os.path.join(os.path.dirname(__file__), "test_data7.json")
    with open(path,"r",encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.parametrize("case", load_data())      #改data为load_data()
def test_get_user(session,case):      #收整个case字典
    r = session.get(f"{BASE_URL}/users/{case['user_id']}")   #对应case内容
    assert r.status_code == 200
    assert case['expected'] in r.json()["name"]              #对应case内容