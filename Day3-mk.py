#认识模块
#①time模块（常用）
import time

print("开始测试")
time.sleep(2)                                #强制等待，自动化里简单等待元素加载（缺点：固定等待，不推荐大量使用）
print("测试完成！")
print(time.strftime("%Y-%m-%d %H:%M:%S"))    #strftime 格式化时间，写测试日志、记录用例执行时间很常用

#②random模块（模拟随机场景）
import random

if random.random() > 0.1:      #模拟测试结果：90%通过，10%失败
    print("用例通过")
else:
    print("用例失败（随机Bug)")

#③结合函数：模拟批量执行测试
import random
import time

def run_test(case_id):
    time.sleep(0.5)
    if random.random() > 0.3:
        return f"用例{case_id}:通过"
    else:
        return f"用例{case_id}:失败"

for i in range(1,6):
    result = run_test(i)
    print(result)


#练习
import  time

def check_login(user,pwd):
    if user != "admin":
        return "用户名错误"
    if pwd != "123456":
        return "密码错"
    return "成功"

tests = [("admin","123456"),("admin","7889"),("bob","123456")]
for u,p in tests:
    print(time.strftime("%H:%M:%S"),check_login(u,p))
    time.sleep(1)


#加练
#①写一个函数，输入一个名字，如果名字是“admin”就输出“欢迎管理员”，否则输出“欢迎用户XXX”  [函数参数与返回值、条件判断]
def test1(user):
    if user == "admin":
        return "欢迎管理员"
    else:
        return f"欢迎用户{user}"
# name = "admin"
# result = test1(name)
# print(result)
user = input("请输入用户名:")
print(test1(user))

#②写一个函数，输入一个数字，判断是正数、负数还是0        [正负数判断]
def test2(num):
    if num > 0:
        return "正数"
    elif num == 0:
        return "0"
    else:
        return "负数"
num = float(input("请输入任意数字:"))     #转成float,数字都能覆盖
print(test2(num))

#③写一个循环，打印1到10中所有的偶数       [循环、条件过滤]
# for i in range(2,11,2):                             #range的步长使用（开始，结束，步长），只适用纯奇偶数
#     print(i)
for i in range(1,11):
    if i % 2 == 0:
        print(i)

#⑤模拟一个简单的计算器:输入两个数和一个运算符（+-*/）,输出结果
def calculator(a,b,op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "除数不能为0"
        return a / b
    else:
        return "不支持的运算符"

a = float(input("请输入任意数字a:"))
b = float(input("请输入任意数字b:"))
op = input("请输入运算符（+-*/）:")
result = calculator(a,b,op)
print("计算结果:",result)

