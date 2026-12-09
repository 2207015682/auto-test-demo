#④写一个函数，输入一个列表，返回列表里最大的数（不用max（），自己比）
def find_max(lst):
    max_num = lst[0]
    for num in lst:
        if num > max_num:
            max_num = num
    return max_num
# l = [1,2,3,4,5,6,7,8,9]
# print(find_max(l))
raw = input("请输入任意逗号隔开的数字列表（如1,2,3，...,4）:")
l = [float(x.strip()) for x in raw.split(",")]              #strip()去掉空格，split(",")按逗号切
print("列表是:",l)
print("最大值是:",find_max(l))