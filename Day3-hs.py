#代码打包
from idlelib.iomenu import errors


def say_hello():            #定义函数
    print("hello world")

say_hello()                 #调用函数
say_hello()

def greet(name):            #参数就是函数的输入
    print(f"您好， {name}")

greet("Michael")            #传不同参数 输出不同
greet("Bob")

def add(a,b):
    return a + b
result = add(3,4)
print(f"3+4={result}")


#重构登录逻辑
def login(username,password):
    """模拟登录：正确返回True,错误返回False"""
    correct_user = "admin"
    correct_pwd = "123456"

    if username == correct_user and password == correct_pwd:
        return True                                          #return一旦执行，函数立刻结束，后面代码不会跑
    else:
        return False

print(login("admin","123456"))
print(login("admin","111111"))
print(login("Bob","123456"))

#进阶
def login_with_lock(username,password,error_count):
    """带错误计数的登录，返回（是否成功，新错误次数，是否锁定）"""
    correct_user = "admin"
    correct_pwd = "123456"

    if username != correct_user:
        print("用户名不存在")
        return False,error_count + 1, error_count + 1 >= 3
    if password != correct_pwd:
        print("密码错误")
        return False,error_count + 1, error_count + 1 >= 3
    print("登录成功")
    return True,0, False                                    #登录成功则错误清零

errors = 0
locked = False
test_cases = [
    ("admin","123456"),
    ("guest","123456"),
    ("admin","111111"),
    ("admin","123456"),
]

for user,pwd in test_cases:
    if locked:
        print("账号已锁定，无法尝试\n")
        break
    success, errors, locked = login_with_lock(user,pwd,errors)     #序列解包 #调用登录函数，接收返回的三个结果，解包赋值
    print(f"当前错误次数:{errors}\n")










