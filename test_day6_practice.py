import requests    #导库
BASE_URL = "https://jsonplaceholder.typicode.com"       #常量，换环境改这

#练习1
def test_get_posts():
    response = requests.get(f"{BASE_URL}/posts")        #URL拼接
    assert response.status_code == 200,f"期望200，实际{response.status_code}"    #断言状态码+错误提示
    print("文章列表获取成功")

#练习2
def test_create_post():
    payload = {
        "title": "今天有好好吃饭吗",
        "body": "上得厅堂下得厨房",
        "userid": 1
    }
    response = requests.post(f"{BASE_URL}/posts",json=payload)             #打包了要传出去，json=payload必须加
    assert response.status_code == 201,f"期望201，实际{response.status_code}"
    print("文章创建成功")

#练习3
# def test_get_comments():
#     response = requests.get(f"{BASE_URL}/comments/1")              #id=1的单条评论，返回字典
#     assert  response.status_code == 200,f"期望200,实际{response.status_code}"
#     print("返回列表")

def test_get_comments():
    response = requests.get(f"{BASE_URL}/comments", params={"postId": 1})   #params=就是把参数拼到问号后面，某文章下的所有评论，返回列表
    assert  response.status_code == 200,f"期望200,实际{response.status_code}"
    data = response.json()
    assert isinstance(data,list),f"期望列表，实际{type(data)}"
    assert len(data) > 0,"评论列表为空"
    print(f"返回列表,共{len(data)}条评论")

def test_create_comments():
    payload = {
        "name": "rsf",
        "email": "comments@test.com",
        "body": "hahaha",
        "postId": 22
    }
    response = requests.post(f"{BASE_URL}/comments", json=payload)
    assert response.status_code == 201,f"期望201,实际{response.status_code}"
    print("创建评论成功")


#Day6   用例comments两条（2接口练习）