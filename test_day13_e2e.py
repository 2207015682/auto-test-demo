import os
import allure                                               #新增导入
import sqlite3                                              #混合测试脚本
import pytest
import requests
from playwright.sync_api import sync_playwright
#配置
BASE = "http://127.0.0.1:5000"
DB = "day13_test.db"

@pytest.fixture(scope="session")
def api_token():
    r = requests.post(f"{BASE}/login", json={"user":"tester","pwd":"123456"})
    assert r.status_code == 200
    return r.json()["token"]
@pytest.fixture
def db_conn():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    yield conn
    conn.close()
@pytest.fixture(autouse=True)
def clean_db():
    conn = sqlite3.connect(DB)
    conn.execute("DELETE FROM orders")
    conn.commit()
    conn.close()
    yield

@allure.title("接口创建订单 → DB校验")                                      #allure装饰器
@allure.severity(allure.severity_level.CRITICAL)

def test_api_create_and_db_check(api_token,db_conn):
    """接口创建订单 → DB校验"""
    no = "E2E-001"
    r = requests.post(f"{BASE}/orders",
                      headers={"Authorization": f"Bearer {api_token}"},
                      json={"order_no":no,"amount":888})
    assert r.status_code == 200 and r.json()["ok"]
    row =db_conn.execute("SELECT * FROM orders WHERE order_no=?",(no,)).fetchone()
    assert row["amount"] == 888 and row["status"] == "paid"
    print("接口+DB校验通过")

@allure.title("UI提交订单 → 接口落库 → DB断言")
@allure.severity(allure.severity_level.BLOCKER)

def test_ui_submit_and_full_chain(api_token,db_conn):
    """UI提交订单 → 接口落库 → DB断言"""
    no = "E2E-002"
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(f"{BASE}/page")
        page.fill("#no",no)
        page.fill("#amt","666")

        page.click("#btn")
        page.wait_for_function(
            "document.getElementById('list').innerText.includes('OK')",
            timeout =  10000
        )
        assert "OK" in page.locator("#list").inner_text()
        browser.close()
    row = db_conn.execute("SELECT * FROM orders WHERE order_no=?", (no,)).fetchone()
    assert row["amount"] == 666 and row["status"] == "paid"
    print("UI+接口+DB全链路通过")

@allure.title("接口GET+DB一致校验")
@allure.severity(allure.severity_level.NORMAL)

def test_api_get_and_ui_consistency(api_token,db_conn):
    """接口GET+DB一致校验"""
    no = "E2E-003"
    requests.post(f"{BASE}/orders",
                  headers={"Authorization": f"Bearer {api_token}"},
                  json={"order_no":no,"amount":777})
    r = requests.get(f"{BASE}/orders/{no}")
    assert r.status_code == 200
    assert r.json()["amount"] == 777 and r.json()["status"] == "paid"
    row = db_conn.execute("SELECT * FROM orders WHERE order_no=?",(no,)).fetchone()
    assert row["amount"] == 777
    print("接口GET+DB一致")


#8 UI+接口+DB混合项目（UI自动化）
#  allure报告