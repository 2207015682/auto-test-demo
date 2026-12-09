import sqlite3
#连接数据库（文件不存在会自动创建）
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

#建一张测试表
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL,
    created_at TEXT
)
""")
conn.commit()

#插入一条数据
cursor.execute(
    "INSERT INTO users (username, email,created_at) VALUES (?,?, ?)",
    ("张三","zhangsan@test.com","2026-12-01")
)
conn.commit()

#查询验证
cursor.execute("SELECT * FROM users WHERE username = ?",("张三",))
result = cursor.fetchone()
print(f"查询结果:{result}")
#result是一个元组：（id,username,email,created_at）

assert result is not None,"数据应该存在"
assert result[1] == "张三","用户名应该是张三"
assert result[2] == "zhangsan@test.com","邮箱应该匹配"
print("数据库基础操作:建表→插入→查询→断言")

cursor.close()
conn.close()


#5 数据库校验1