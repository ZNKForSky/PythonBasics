# 算术运算符示例：加减乘除、取整、取余、幂
a = 10
b = 3

# 加法：将两个数相加
add_result = a + b          # 10 + 3 = 13

# 减法：将右侧数从左侧数中减去
sub_result = a - b          # 10 - 3 = 7

# 乘法：两数相乘
mul_result = a * b          # 10 * 3 = 30

# 除法：得到浮点结果（真除）
div_result = a / b          # 10 / 3 ≈ 3.333...

# 取整除法（地板除）：只保留整数部分，向下取整
floordiv_result = a // b    # 10 // 3 = 3

# 取余（模运算）：得到除法后的余数
mod_result = a % b          # 10 % 3 = 1

# 幂运算：a 的 b 次方
pow_result = a ** b         # 10 ** 3 = 1000


# 比较运算符：返回布尔值 True / False
print("比较运算：")
print(a > b)   # 大于：10 是否大于 3？True
print(a < b)   # 小于：10 是否小于 3？False
print(a == b)  # 等于：10 是否等于 3？False
print(a != b)  # 不等于：10 是否不等于 3？True
print(a >= b)  # 大于等于：10 是否 ≥ 3？True
print(a <= b)  # 小于等于：10 是否 ≤ 3？False


# 逻辑运算符：与(and)、或(or)、非(not)
x = True
y = False

# and：两条件都为真才为真
print("\n逻辑运算：")
print(x and y)  # True and False → False

# or：任一条件为真即为真
print(x or y)   # True or False → True

# not：取反
print(not x)    # not True → False


# 位运算符：直接对整数的二进制位进行操作
m = 0b1100   # 12
n = 0b1010   # 10

print("\n位运算：")
print(bin(m & n))   # 按位与：1100 & 1010 → 1000 (0b1000 = 8)
print(bin(m | n))   # 按位或：1100 | 1010 → 1110 (0b1110 = 14)
print(bin(m ^ n))   # 按位异或：相同为0，不同为1 → 0110 (0b0110 = 6)
print(bin(~m))      # 按位取反：~12 → -13（补码表示）
print(bin(m << 2))  # 左移2位：1100 → 110000 (0b110000 = 48)
print(bin(m >> 2))  # 右移2位：1100 → 11 (0b11 = 3)


# 赋值运算符：将运算结果直接赋回变量
count = 5
count += 3   # 等价于 count = count + 3 → 8
count -= 2   # 等价于 count = count - 2 → 6
count *= 4   # 等价于 count = count * 4 → 24
count //= 5  # 等价于 count = count // 5 → 4
count **= 2  # 等价于 count = count ** 2 → 16
print("\n赋值运算后 count =", count)


# 成员运算符：判断元素是否在序列中
lst = [1, 2, 3, 4]
print("\n成员运算：")
print(3 in lst)      # 3 是否在列表中？True
print(5 not in lst)  # 5 是否不在列表中？True


# 身份运算符：比较两个变量是否指向同一对象（内存地址）
p = [1, 2, 3]
q = p
r = [1, 2, 3]

print("\n身份运算：")
print(p is q)      # p 和 q 指向同一列表？True
print(p is not r)  # p 和 r 虽然内容相同，但不是同一对象？True
