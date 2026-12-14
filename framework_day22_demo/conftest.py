#公共fixture
import json
import pytest
from api.user_api import UserApi

@pytest.fixture
def user_api():
    """全局fixture：所有用例直接用user_api参数即可"""
    return UserApi()

def load_json(filename):
    """从data/目录读JSON，返回列表"""
    path =f"data/{filename}"
    with open(path,encoding="utf-8") as f:
        return json.load(f)