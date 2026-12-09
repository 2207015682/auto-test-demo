import pytest
import requests
BASE_URL = "https://jsonplaceholder.typicode.com"
#=== fixture:公共 headers ===
@pytest.fixture
def base_headers():
    return {"Content-Type": "application/json"}
#=== 参数化:多组用户查询 ===
user_test_data = [
    (1, 200),
    (2, 200),
    (999, 404),
]
@pytest.mark.parametrize("user_id, expected_status", user_test_data)
def test_get_user_status(base_headers, user_id, expected_status):
    """参数化验证不同用户ID的返回状态"""
    response = requests.get(f"{BASE_URL}/users/{user_id}", headers=base_headers)
    assert response.status_code == expected_status,\
        f"user_id={user_id} 期望{expected_status},实际{response.status_code}"
    print(f"user_id={user_id} → {expected_status}")
#=== 参数化:创建+校验 ===
create_data = [
    {"title": "文章A", "body": "内容A","userId":1},
    {"title": "文章B", "body": "内容B","userId":2},
]
@pytest.mark.parametrize("payload", create_data)
def test_create_post(base_headers, payload):
    """参数化创建文章"""
    response = requests.post(f"{BASE_URL}/posts", json=payload, headers=base_headers)
    assert response.status_code == 201
    data = response.json()
    assert data.get("title") == payload["title"]
    print(f"创建文章 '{payload['title']}' 成功")


#Day7  整合（3接口项目）