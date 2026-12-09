#模拟真实登录流程
import requests
BASE_URL = "https://httpbin.org"
def test_login_and_use_token():
    """模拟完整流程:登录 → 拿token → 调业务接口"""
    # === 第一步:模拟登录，获取token ===
    login_data = {
        "username": "testuser",
        "password": "testpass123"
    }
    #httpbin 的 /post接口会把你发的数据原样返回，用来模拟登录响应
    login_resp = requests.post(f"{BASE_URL} /post", json=login_data)
    assert login_resp.status_code == 200,"登录请求应该成功"
    #模拟:服务器返回token（实际项目里从login_resp.json()里取）
    fake_token = "eyJhbGci0iJIUzI1NiIsInR5cCI6IkpXVCJ9.xxxxxx"
    print(f"模拟登录成功，拿到token:{fake_token[:20]}...")

    # === 第二步:用token 调业务接口 ===
    headers = {
        "Authorization": f"Bearer {fake_token}",
        "Content-Type": "application/json"
    }
    #用 token访问需要鉴权的接口
    biz_resp = requests.post(f"{BASE_URL} /bearer", headers=headers)
    assert biz_resp.status_code == 200,f"业务接口应该返回200，实际{biz_resp.status_code}"
    print("带着token调业务接口成功")

    # === 第三步:用token发数据 ===
    post_data = {"action":"create_order","amount":100}
    create_resp = requests.post(f"{BASE_URL} /post", json=post_data, headers=headers)
    assert create_resp.status_code == 200
    print(f"带着token创建数据成功，返回:{create_resp.json().get('json')}")

if __name__ == "__main__":
    test_login_and_use_token()
    print("登录流程完成")


#4token鉴权2