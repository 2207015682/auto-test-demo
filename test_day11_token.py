import pytest
import requests
BASE_URL = "https://httpbin.org"

@pytest.fixture
def auth_headers():
    """fixture:模拟登录，返回带token的请求头"""
    #实际项目里这里应该是：
    #login_resp = requests.post(f"{BASE_URL}/login",json={"username":"...","password":"..."})
    #token = login_resp.json()["token"]

    #今天模拟一个 token
    fake_token = "eyJhbGci0iJIUzI1NiIsInR5cCI6IkpXVCJ9.xxxxxx"

    headers = {
        "Authorization": f"Bearer {fake_token}",
        "Content-Type": "application/json"
    }
    print(f"[fixture] 准备带token的请求头")
    return headers

def test_get_user_profile(auth_headers):
    """测试获取用户信息（需要登录）"""
    response = requests.get(f"{BASE_URL}/bearer", headers=auth_headers)
    assert response.status_code == 200,f"获取用户信息失败:{response.status_code}"
    print("获取用户信息成功")

def test_create_order(auth_headers):
    """测试创建订单（需要登录）"""
    order_data = {"product": "测试商品", "quantity": 2}
    response = requests.post(f"{BASE_URL}/post", headers=auth_headers, json=order_data)
    assert response.status_code == 200,f"创建订单失败:{response.status_code}"
    print("创建订单成功")

def test_query_orders(auth_headers):
    """测试查询订单列表（需要登录）"""
    response = requests.get(f"{BASE_URL}/bearer", headers=auth_headers)
    assert response.status_code == 200
    print("查询订单列表成功")

def test_delete_order(auth_headers):
    """测试删除订单（需要登录）"""
    response = requests.delete(f"{BASE_URL}/delete", headers=auth_headers)
    assert response.status_code == 200,f"删除订单失败:{response.status_code}"
    print("删除订单成功")


#4token鉴权3