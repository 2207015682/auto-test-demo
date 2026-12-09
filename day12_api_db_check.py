#模拟接口请求前后查DB
import sqlite3
import requests
DB_PATH = "test.db"
BASE_URL = "https://httpbin.org"

def get_db_connection():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row       #让查询结果可以用列名访问
    return conn

def test_create_user_and_verify_db():
    """模拟:调接口创建用户 → 查数据库验证真的写入了"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # === 请求前:查当前用户总数 ===
    cursor.execute("SELECT COUNT(*) FROM users")
    before_count = cursor.fetchone()[0]
    print(f"创建前用户数: {before_count}")

    # === 模拟调“创建用户"接口 ===
    #用httpbin 的/post 模拟，实际项目是调真实的 /api/user/create
    new_user = {
        "username": "testuser_001",
        "password": "123456",
        "email": "test001@company.com",
    }
    response = requests.post(f"{BASE_URL}/post", json=new_user)
    assert response.status_code == 200,f"接口请求失败: {response.status_code}"
    print("创建用户接口返回成功")

    # === 模拟:接口成功后，往数据库也插入一条（实际项目是接口内部写的，这里是手动模拟）===
    cursor.execute(
        "INSERT INTO users (username, email, created_at) VALUES (?, ?, ?)",
        ("testuser_001","test001@company.com","2026-12-01")
    )
    conn.commit()

    # === 请求后:再查用户总数 ===
    cursor.execute("SELECT COUNT(*) FROM users")
    after_count = cursor.fetchone()[0]
    print(f"创建后用户数: {after_count}")

    # === 断言:数量增加了1 ===
    assert after_count == before_count +1,f"应该增加1条，实际增加{after_count - before_count}条"
    print("用户总数增加了1条，符合预期")

    # === 断言:新插入的数据字段正确 ===
    cursor.execute("SELECT * FROM users WHERE username = ?", ("testuser_001",))
    db_record = cursor.fetchone()
    assert db_record is not None,"新用户应该在数据库里存在"
    assert db_record[1] == "testuser_001",f"用户名应该是testuser_001,实际{db_record[1]}"
    assert db_record[2] == "test001@company.com",f"邮箱不匹配，实际{db_record[2]}"
    print(f"数据库字段校验通过:{db_record}")

    cursor.close()
    conn.close()

if __name__ == "__main__":
    test_create_user_and_verify_db()
    print("接口+数据库校验")


#5 数据库校验2