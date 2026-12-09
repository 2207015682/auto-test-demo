import pytest
import sqlite3
DB_PATH = "test.db"

@pytest.fixture
def db_conn():
    """fixture：提供数据库连接，测试结束自动关闭"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    #确保表存在
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              order_no TEXT NOT NULL,
              amount INTEGER NOT NULL,
              status TEXT NOT NULL
        )
     """)
    conn.commit()
    yield conn          #把连接交给测试函数使用
    conn.close()        #测试结束后关闭连接

def test_insert_and_query(db_conn):
    """测试：插入订单 → 查询验证"""
    cursor = db_conn.cursor()
    #插入
    cursor.execute(
        "INSERT INTO orders (order_no, amount, status) VALUES (?, ?, ?)",
        ("0RD-001",299,"paid")
    )
    db_conn.commit()
    #查询
    cursor.execute("SELECT * FROM orders WHERE order_no=?", ("0RD-001",))
    record = cursor.fetchone()
    assert record is not None,"订单应该存在"
    assert record["order_no"] == "0RD-001",f"订单号不对：{record['order_no']}"
    assert record["amount"] ==  299,f"金额不对：{record['amount']}"
    assert record["status"] == "paid",f"状态不对：{record['status']}"
    print("订单插入并校验通过")

def test_count_before_after(db_conn):
    """测试 ：插入前后数量对比"""
    cursor = db_conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM orders")
    before = cursor.fetchone()[0]
    cursor.execute(
        "INSERT INTO orders (order_no, amount, status) VALUES (?, ?, ?)",
        ("0RD-002",599,"pending")
    )
    db_conn.commit()
    cursor.execute("SELECT COUNT(*) FROM orders")
    after = cursor.fetchone()[0]
    assert after == before + 1,f"应该增加1条，实际{after - before}"
    print("数量对比断言通过")

def test_update_and_verify(db_conn):
    """测试：更新订单状态 → 查DB验证"""
    cursor = db_conn.cursor()
    #先插入
    cursor.execute(
        "INSERT INTO orders (order_no, amount, status) VALUES (?, ?, ?)",
        ("0RD-003",99,"pending")
    )
    db_conn.commit()
    #更新状态
    cursor.execute(
        "UPDATE orders SET status=? WHERE order_no=?",
        ("paid","0RD-003")
    )
    db_conn.commit()

    #验证
    cursor.execute("SELECT status FROM orders WHERE order_no=?", ("0RD-003",))
    status = cursor.fetchone()["status"]
    assert status == "paid",f"状态应该是paid,实际{status}"
    print("更新后数据库校验通过")

def test_delete_and_verify(db_conn):
    """测试：删除订单 → 查DB确认不存在"""
    cursor = db_conn.cursor()
    #先插入
    cursor.execute(
        "INSERT INTO orders (order_no, amount, status) VALUES (?, ?, ?)",
        ("0RD-004", 1299, "rsf")
    )
    db_conn.commit()
    #删除
    cursor.execute(
        "DELETE FROM orders WHERE order_no=?",("0RD-004",))
    db_conn.commit()
    #确认不存在
    cursor.execute("SELECT * FROM orders WHERE order_no=?", ("0RD-004",))
    record = cursor.fetchone()
    assert record is None, "删除后订单应该不存在"
    print("删除后数据库确认不存在")


#5 数据库校验3