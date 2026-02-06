"""
输入介绍:
输入指的是:用户键盘录入数据，我们来接收这些数据。

格式:
变量名=input(提示信息')

细节:
无论用户录入什么数据，默认都会当做字符串来接收。
"""

age = input("请输入您的年龄(整数)：")
print(type(age))
user_age = int(age)
print(f"您的年龄是：{user_age}")

age = eval(input("请输入您的年龄(整数)："))
print("三年后您的年龄是：", age + 3)
print("三年后您的年龄是：%d" % (age + 3))
print(f"三年后您的年龄是：{age +3}")
