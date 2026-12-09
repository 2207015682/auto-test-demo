import pytest                           #①导库--参数化要用
import requests                         #②发请求要用

BASE_URL = "https://jsonplaceholder.typicode.com"         #③存地址
#④测数据--一行就是一组
data = [
    (1, "Leanne"),
    (2, "Ervin"),
]
#⑤参数化:把data里的每组，依次塞给user_id,expected
@pytest.mark.parametrize("user_id, expected", data)
def test_get_user(user_id, expected):          #⑥函数收参，对应⑤的引号参数
    r = requests.get(f"{BASE_URL}/users/{user_id}")    #⑦发请求
    assert r.status_code == 200                        #⑧断言状态码
    assert expected in r.json()["name"]                #⑨断言名字