import pytest
import requests
BASE_URL = "https://jsonplaceholder.typicode.com"
#测试数据：列表里每个元组就是一组参数
test_data = [
    #(user_id,expected_name_keyword)
    (1, "Leanne"),
    (2, "Ervin"),
    (3, "Clementine"),
]

@pytest.mark.parametrize("user_id,expected_name",test_data)
def test_get_user_by_id(user_id,expected_name):
    """一条函数，跑3组不同数据"""
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    assert response.status_code == 200,f"user_id={user_id} 返回{response.status_code}"
    data = response.json()
    assert expected_name in data["name"],f"期望名字含‘{expected_name}',实际为'{data['name']}'"
    print(f"user_id={user_id},名字={data['name']}")


#Day7  参数化