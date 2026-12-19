#公共fixture
import json
import pytest
import allure
from utils.logger import logger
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

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """每个用例执行后，把日志关键行挂进Allure"""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        #失败用例额外挂日志提示
        if report.failed:
            allure.attach(
                f"用例失败:{item.name}\n查看 logs/目录获取完整日志",
                "失败提示",allure.attachment_type.TEXT
            )