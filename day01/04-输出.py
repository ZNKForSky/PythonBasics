name = "Lufyy"
age = 18
salary = 10000.68886699
is_ai_rookie = True
income_level = "10"
# 使用 % 格式化输出（占位符）：
print(
    "个人信息如下:姓名：%s,年龄：%d,薪资：%f,是否是新手：%s"
    % (name, age, salary, is_ai_rookie)
)
# 占位符的特殊写法:%6d → 期望得到6位数的整数,不够前边补空格；%06d→期望得到6位数的整数,不够前边补0
print("我的薪资是%.2f" % salary)
print("我的薪资是%6d" % salary)
print("我的薪资是%06d" % salary)
print("我的薪资是%2d" % salary)  # 不够2位数，前边补空格，够2位数，不补
print("我的薪资是%02d" % salary)  # 不够2位数，前边补0，够2位数，不补


print("-" * 60)
# 使用 f-string 格式化输出（插值表达式）：
print(f"Name: {name}, Age: {age}, Salary: {salary}, Is Rookie: {is_ai_rookie}")
print("-" * 60)

# 特殊写法：两个%表示一个%，如：print("100%%")表示输出100%
print(f"我的收入水平已经达到了全世界前{income_level}%")
print(
    "个人信息如下:姓名：%s,年龄：%d,薪资：%f,是否是新手：%s,收入水平：世界10%%"
    % (name, age, salary, is_ai_rookie)
)
print("-" * 60)
