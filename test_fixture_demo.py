import pytest
import requests
BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture                                      #定义一个“夹具”
def session():
    """创建一个session对象，所有测试共用"""
    s = requests.Session()
    print("[前置] 创建 session")
    yield s                                          #yield前是前置，后面是后置
    print("[后置] 关闭 session")
    s.close()

def test_get_users_with_fixture(session):
    """用fixture提供的session发请求"""
    response = session.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    print("fixture 方式获取用户列表成功")

def test_get_posts_with_fixture(session):
    """同一个session，不用重复创建"""
    response = session.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    print("fixture方式获取文章列表成功")


#Day7  fixture