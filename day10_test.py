#测试数据驱动(多组关键词批量跑)

import re
import pytest
from playwright.sync_api import sync_playwright,expect

def safe_name(text:str)->str:
    """清洗文件名：只保留字母数字下划线，避免中文/空格导致截图路径报错"""
    return re.sub(r"[^\w]","_",str(text),flags=re.UNICODE)[:40]

def search_token(keyword:str)->str:
    """提取关键词里的英文/数字片段作宽松校验；纯中文则取前2字"""
    m = re.search(r"[A-Za-z0-9]+",keyword)
    return m.group().lower() if m else keyword[:2]

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False,slow_mo=500)
        context = browser.new_context()
        pg = context.new_page()
        yield pg
        context.close()
        browser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        pg = item.funcargs.get("page")
        print(f"[DEBUG] failed={report.failed},pg={pg}")           #调试
        if pg:
            import os
            path =os.path.abspath(f"fail_{safe_name(item.name)}.png")
            try:
                pg.screenshot(path=path,full_page=True)
                print(f"失败截图已保存:{path}")
            except Exception as e:
                print(f"失败截图保存异常:{e}")



@pytest.mark.parametrize("keyword",[                                         #要会改数据加关键词=加一条用例
    "playwright",
    "python自动化",
    "软件测试工具",
])

def test_bing_search(page,keyword):
    page.goto("https://www.bing.com")
    page.wait_for_timeout(1000)
    #操作
    page.locator("input[name='q']").fill(keyword)
    page.keyboard.press("Enter")
    #断言（第一条可见+标题含宽松校验词）
    first = page.locator("h2 a").first
    expect(first).to_be_visible(timeout=8000)
    first_title = first.inner_text()
    token = search_token(keyword)
    assert token in first_title.lower(), f"{keyword}搜索结果异常:{first_title}"             #要会改断言的宽松程度
    # if keyword == "python自动化":
    #     page.screenshot(path="fail_故意验证.png",full_page=True)
    #     print("失败截图已保存:fail_故意验证.png")
    #     assert "不可能出现的词" in first_title, f"{keyword}故意验证失败截图"
    # else:
    #     assert token in first_title.lower(),f"{keyword}搜索结果异常:{first_title}"
        # 截图(纯英文文件名)
    page.screenshot(path=f"success_{safe_name(keyword)}.png",full_page=True)              #要会改截图文件名
    print(f"{keyword}通过,标题:{first_title}")



#6 playwright断言+截图+数据驱动（UI自动化）