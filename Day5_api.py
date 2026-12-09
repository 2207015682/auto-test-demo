import requests
#GET请求
print("=== GET 获取用户列表 ===")
response = requests.get("https://jsonplaceholder.typicode.com/users")
print(f"状态码:{response.status_code}")
print(f"返回数据(前200字):{response.text[:200]}")
print()
#GET带参数
print("=== GET 获取单个用户 ===")
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
data = response.json()                           #转成Python字典
print(f"用户名:{data['name']}")
print(f"邮箱:{data['email']}")
print()
#POST请求
print("=== POST 创建用户 ===")
payload = {
    "name": "测试用户",
    "username": "testuser",
    "email": "test@test.com"
}
response = requests.post("https://jsonplaceholder.typicode.com/users")
print(f"状态码:{response.status_code}")
print(f"返回:{response.json()}")
print()
#PUT请求
print("=== PUT 更新用户 ===")
update_data = {
    "name": "修改后的名字",
    "username": "updateduser",
    "email": "updated@test.com"
}
response = requests.put("https://jsonplaceholder.typicode.com/users/1")
print(f"状态码:{response.status_code}")
print(f"返回:{response.json()}")
print()
#DELETE请求
print("=== DELETE 删除用户 ===")
response = requests.delete("https://jsonplaceholder.typicode.com/users/1")
print(f"状态码:{response.status_code}")


#Day5 requests练习