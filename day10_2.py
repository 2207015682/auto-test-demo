# === 2.pytest失败自动截图（重点） ===
import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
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
        page = item.funcargs.get("page")
        if page:
            page.screenshot(path=f"fail_{item.name}.png",full_page=True)
            print(f"失败截图已保存:fail_{item.name}.png")


# # === 2.全程截图 ===
# page.screenshot(path="result.png",full_page=True)
