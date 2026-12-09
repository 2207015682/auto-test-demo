#①变量和数据类型                                                           #变量名：只能字母、数字（不能在开头）、下划线，区分大小写，不能用 Python 关键字（比如 `if`、`def`）
name = "小冉"                                                             #str 字符串：文字，一定要用引号包裹（单 / 双引号都行）
age = 22                                                                 #int 整数：不带小数点的数字
height = 1.75                                                            #float 浮点数：带小数点的数字
is_tester = True                                                         #bool 布尔值：只有 `True` / `False`，首字母必须大写
print(f"{name} 今年 {age} 岁，身高{height}米，是测试工程师：{is_tester}")      #print(f"xxxx{变量}xxxx")  这是f-string（格式化字符串字面量）



#②if判断                       Python靠缩进区分代码块，`if/elif/else`里面的 print 前面必须缩进（一般 4 个空格）
score = 100

if score >= 90:
    print("优秀")
elif score >= 60:              # elif 否则如果：分数不满足>=90，再判断是否>=60 ( 多个分支判断，前面条件满足就不会走后面 )
    print("及格")
else:                          # else：上面所有条件都不成立时执行
    print("不及格")



#③for循环                        知道循环多少次
for i in range(1, 11):          #i从1遍历到10（range左闭右开：取1,2...10，不包含11）
    print(f"第{i}次执行测试")     #模拟执行10次测试



#④while循环                           满足某个条件才循环（很适合接口重试、轮询等待）
count = 0
while count < 10:
    print(f"重试第{count + 1}次")
    count += 1                       #重点：自增操作，一定要写，不然 count 永远等于 0，条件永远成立，进入死循环（等价于 count = count + 1）



#⑤列表和字典
bugs = ["登录失败","按钮错位","文字重叠"]       #列表用[]包裹，元素用逗号隔开
for bug in bugs:
    print(f"发现bug:{bug}")                 #靠下标数字取值


test_case = {"id":1,"name":"登录测试","result":"Pass"}                 #字典使用{}，以键值对key:value形式存储测试用例信息
                                                                     #键一般用字符串，区分大小写
print(f"用例名称:{test_case['name']},结果:{test_case['result']}")       #通过 字典[键名] 的方式取出对应的值（靠 key 取值）



#练习一
correct_user = "admin"
correct_pwd = "123456"

user = "admin"
pwd = "987654"
if user == correct_user and pwd == correct_pwd:
    print("登录成功")
elif user != correct_user:
    print("用户名不存在！")
elif pwd != correct_pwd:
    print("密码错误！")

#进阶练习
correct_user = "admin"
correct_pwd = "123456"

error_count = 0
max_errors = 3
is_locked = False

while error_count < max_errors and not is_locked:
    user = input("请输入用户名:")
    pwd = input("请输入密码:")

    if user != correct_user:
        print("用户名不存在！")
        error_count += 1
    elif pwd != correct_pwd:
        print("密码错误")
        error_count += 1
    else:
        print("登录成功")
        break
    if error_count > 0 and error_count < max_errors:
        print(f"还能尝试{max_errors - error_count}次")
    if error_count >= max_errors:
        is_locked = True
        # print("错误次数过多，账号已锁定！")
if is_locked:
    print("系统已锁定，请联系管理员重置")



