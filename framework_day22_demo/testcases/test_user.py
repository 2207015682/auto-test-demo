#用例层(只写业务逻辑+断言)
import pytest
import allure
from conftest import load_json
from api.assertions import assert_status,assert_json_field               #新增

@allure.feature("用户模块")                   #一级分类（模块）
@allure.story("登录")                        #二级分类（场景）

class TestUser:
    @allure.title("登录并获取请求头")           #用例标题（支持{参数}）
    @allure.severity(allure.severity_level.CRITICAL)       #优先级
    def test_login_and_headers(self,user_api):
        r = user_api.login("test","123")
        # assert r.status_code == 200   #旧断言
        assert_status(r,200)         #新封装断言    校验HTTP状态码
        assert_json_field(r,"url",exist_only=True)   #校验响应有url字段

        h = user_api.get_headers()
        # assert h.status_code == 200
        assert_status(h,200)                        #复用，不重复写assert

    @allure.title("多组数据登录-{user}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize(
        "user,pwd,expect_code",
            [(d["user"], d["pwd"], d["expect_code"]) for d in load_json("login_data_day23.json")]
            # ("test","123",200),           #正常
            # ("","123",200),               #空用户名（httpbin照返200，只是演示机制）
            # ("admin","wrong",200),        #错密码
    )
    def test_login_multi(self,user,pwd,expect_code,user_api):
        r = user_api.login(user,pwd)
        # assert r.status_code == expect_code
        assert_status(r,expect_code)                #参数化的期望码也封装

    # def test_get_json(user_api):                 #调用断言
    #     r = user_api.get_json()
    #     assert r.status_code == 200
    #     assert "slideshow" in r.json()