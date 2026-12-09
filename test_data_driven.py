import pytest
import requests
import json
import os
BASE_URL = "https://jsonplaceholder.typicode.com"
#读取JSON 数据文件
def load_test_data():
    file_path = os.path.join(os.path.dirname(__file__),"test_data.json")
    with open(file_path,"r",encoding="utf-8") as f:
        return json.load(f)

#用parametrize +外部数据
@pytest.mark.parametrize("payload", load_test_data())
def test_create_post_with_data_file(payload):
    """从JSON文件读数据，驱动测试"""
    response = requests.post(f"{BASE_URL}/posts",json=payload)
    #空标题的用例预期可能不同，这里简单校验状态码
    if payload["title"] == "":
        #假接口不管标题为空，这可能返回400
       assert response.status_code in (200,201,400),f"空标题场景状态码异常:{response.status_code}"
    else:
        assert  response.status_code == 201,f"期望201,实际{response.status_code}"
    print(f"标题='{payload['title']}' 的请求完成，状态码={response.status_code}")

#Day7  数据分离