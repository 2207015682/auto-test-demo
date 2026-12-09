import requests
BASE_URL = "https://jsonplaceholder.typicode.com"
def test_get_users_list():
    """测试获取用户列表"""
    response = requests.get(f"{BASE_URL}/users")
    #断言状态码
    assert response.status_code == 200,f"期望200,实际{response.status_code}"
    #断言返回的是列表
    data = response.json()
    assert isinstance(data,list),f"期望返回列表，实际返回{type(data)}"
    #断言列表不为空
    assert len(data) > 0,"用户列表为空"
    print(f"用户列表获取成功，共{len(data)}个用户")

def test_get_single_user():
    """测试获取单个用户"""
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200,f"期望200,实际{response.status_code}"
    data = response.json()
    #断言返回的字段存在
    assert "name" in data,"返回数据缺少name字段"
    assert "email" in data,"返回数据缺少email字段"
    print(f"单个用户获取成功:{data['name']}")

def test_create_user():
    """测试创建用户"""
    payload = {
        "name":"测试用户",
        "username":"testuser",
        "email":"test@test.com"
    }
    response = requests.post(f"{BASE_URL}/users", json=payload)
    assert response.status_code == 201,f"期望201,实际{response.status_code}"
    data = response.json()
    #先确认类型，再取字段（防御式写法）
    if isinstance(data,dict):
        assert data.get("name") == "测试用户","返回的用户名不匹配"
        print(f"用户创建成功，返回id={data.get('id')}")
    else:
        #jsonplaceholder假接口会返回列表，这里只校验非空即可
        assert len(data) > 0,"返回列表为空"
        print(f"用户创建成功(返回列表,长度{len(data)})")

def test_update_user():
    """测试更新用户"""
    update_data = {
        "name": "修改后的名字",
        "username": "updateuser",
        "email": "update@test.com"
    }
    response = requests.put(f"{BASE_URL}/users/1", json=update_data)
    assert response.status_code == 200,f"期望200,实际{response.status_code}"
    data = response.json()
    assert data["name"] == "修改后的名字","更新后的名字不匹配"
    print(f"用户更新成功:{data['name']}")

def test_delete_user():
    """测试删除用户"""
    response = requests.delete(f"{BASE_URL}/users/1")
    assert response.status_code == 200,f"期望200,实际{response.status_code}"
    print("用户删除成功")

def test_get_user_wrong_assertion():
    """故意写错断言，看pytest怎么报失败"""
    response = requests.get(f"{BASE_URL}/users/999")
    #这个接口id不存在会返回404，但我们故意断言200
    assert response.status_code == 200, f"期望200,实际{response.status_code}"

# def test_get_user_wrong_assertion():
#     """故意写错断言，看pytest怎么报失败"""
#     response = requests.get(f"{BASE_URL}/users/999")
#     print(f"\n实际状态码:{response.status_code},返回体:{response.text}")
#     assert response.status_code == 200

# def test_get_user_not_exist():
#     """测试查询不存在的用户"""
#     response = requests.get(f"{BASE_URL}/users/999")
#     assert response.status_code in (200,404) ,f"状态码异常:{response.status_code}"
#     if response.status_code == 404:
#         pass
#     else:
#         data = response.json()
#         assert data == {} or data == [],f"不存在的用户应返回空,实际:{data}"




#Day6  主用例，带断言（1用户接口测试）