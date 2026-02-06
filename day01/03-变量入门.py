a = 100
b = True
c = 66.666
type(a)
print(a)
print(type(a))
print(id(a))
print(b)
print(type(b))
print(id(b))
print(c)
print(type(c))
print(id(c))

"""
交换两个int类型变量的所有方式
"""
# 初始化两个int变量
x = 10
y = 20
print(f"初始值：x={x}, y={y}")

# 方式一：使用临时变量（最常用，最易理解）
print("\n方式一：使用临时变量")
x, y = 10, 20
temp = x
x = y
y = temp
print(f"交换后：x={x}, y={y}")

# 方式二：使用元组打包和拆包（Python特有，最简洁优雅）
print("\n方式二：元组打包和拆包（Python特有）")
x, y = 10, 20
x, y = y, x
print(f"交换后：x={x}, y={y}")

# 方式三：使用算术运算 - 加减法（仅适用于数值类型）
print("\n方式三：使用加减法")
x, y = 10, 20
x = x + y  # x = 30
y = x - y  # y = 30 - 20 = 10
x = x - y  # x = 30 - 10 = 20
print(f"交换后：x={x}, y={y}")

# 方式四：使用算术运算 - 乘除法（仅适用于数值类型，且不能为0）
print("\n方式四：使用乘除法")
x, y = 10, 20
x = x * y  # x = 200
y = x / y  # y = 200 / 20 = 10.0
x = x / y  # x = 200 / 10 = 20.0
x, y = int(x), int(y)  # 转回int类型
print(f"交换后：x={x}, y={y}")

# 方式五：使用异或运算（位运算，仅适用于整数，性能较好）
print("\n方式五：使用异或运算（位运算）")
x, y = 10, 20
x = x ^ y  # x = 10 ^ 20
y = x ^ y  # y = (10 ^ 20) ^ 20 = 10
x = x ^ y  # x = (10 ^ 20) ^ 10 = 20
print(f"交换后：x={x}, y={y}")

# 方式六：使用列表（通过索引交换）
print("\n方式六：使用列表")
x, y = 10, 20
arr = [x, y]
arr[0], arr[1] = arr[1], arr[0]
x, y = arr[0], arr[1]
print(f"交换后：x={x}, y={y}")

# 方式七：使用字典（通过键值交换）
print("\n方式七：使用字典")
x, y = 10, 20
dict_swap = {"x": x, "y": y}
dict_swap["x"], dict_swap["y"] = dict_swap["y"], dict_swap["x"]
x, y = dict_swap["x"], dict_swap["y"]
print(f"交换后：x={x}, y={y}")

# 方式八：使用函数（封装交换逻辑）
print("\n方式八：使用函数封装")


def swap(a, b):
    return b, a


x, y = 10, 20
x, y = swap(x, y)
print(f"交换后：x={x}, y={y}")

# 总结：推荐使用方式二（元组拆包），最Pythonic且性能好
