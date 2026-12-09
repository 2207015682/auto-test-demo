import pytest
import allure
from playwright.sync_api import sync_playwright

@allure.feature("UI测试")
@allure.story("页面操作")
class TestUIWithScreenshot:
    @allure.title("百度搜索-正常流程")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_baidu_search(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            with allure.step("打开百度首页"):
                page.goto("https://www.baidu.com")
                allure.attach(
                    page.screenshot(),
                    name="百度首页",
                    attachment_type=allure.attachment_type.PNG
                )
            with allure.step("输入关键词并搜索"):
                page.fill("#kw","软件测试")
                page.click("#su")
                page.wait_for_timeout(2000)
                allure.attach(
                    page.screenshot(),
                    name="搜索结果页",
                    attachment_type=allure.attachment_type.PNG
                )
            with allure.step("断言标题包含关键词"):
                assert "软件测试" in page.title()
            browser.close()

    @allure.title("故意失败的用例-演示截图")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_deliberate_failure(self):
        """这个用例故意失败，演示失败截图"""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            with allure.step("打开百度首页"):
                page.goto("https://www.baidu.com")
                allure.attach(
                    page.screenshot(),
                    name="失败时的截图",
                    attachment_type=allure.attachment_type.PNG
                )
            with allure.step("故意断言失败"):
                assert "不存在的文字" in page.title()
            browser.close()


#UI测试失败自动截图