import requests
BASE_URL = "https://httpbin.org"
#模拟:你通过某种方式拿到了一个token（实际项目是调登录接口拿的）
TOKEN = "my-fake-token-abc123"
def test_without_token():
    """没有 token，请求被拒绝"""
    headers = {"Authorization": f"Bearer wrong-token"}
    response = requests.get(f"{BASE_URL}/bearer", headers=headers)
    print(f"无token状态码:{response.status_code}")                           #401
    assert response.status_code == 401,"没有token 应该返回401"
    print("无token被拒绝，符合预期")

def test_with_token():
    """带着正确的 token,请求成功"""
    headers = {"Authorization": f"Bearer {TOKEN}"}
    response = requests.get(f"{BASE_URL}/bearer", headers=headers)
    print(f"有token状态码:{response.status_code}")                           #200
    assert response.status_code ==200,f"有token应该返回200，实际{response.status_code}"
    print("有token请求成功")

if __name__ == "__main__":
    test_without_token()
    test_with_token()
    print("token基础")


#4token鉴权1