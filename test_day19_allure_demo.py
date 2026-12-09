#Allure常用装饰器
from unittest import result

import pytest
import allure
@allure.feature("用户管理")                #大模块
@allure.story("登录功能")                  #子功能
class TestUserLogin:
    @allure.title("正常登录—管理员账号")     #自定义用例标题
    @allure.severity(allure.severity_level.CRITICAL)    #严重等级
    def test_login_admin(self):
        with allure.step("输入用户名"):
            username = "admin"
        with allure.step("输入密码"):
            password = "123456"
        with allure.step("发送登录请求"):
            #模拟登录
            token = "fake_token_abc"
        with allure.step("断言返回 token"):
            assert token is not None
            assert len(token) > 0
    @allure.title("登录失败-密码错误")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_wrong_password(self):
        with allure.step("输入错误密码"):
            password = "wrong_pwd"
        with allure.step("发送登录请求"):
            result = {"code":401,"msg":"密码错误"}
        with allure.step("断言返回错误码"):
            assert result["code"] == 401
            assert "错误" in result["msg"]
    @allure.title("登录失败-账号不存在")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.skip(reason="该接口暂未实现")
    def test_login_user_not_exist(self):
        pass