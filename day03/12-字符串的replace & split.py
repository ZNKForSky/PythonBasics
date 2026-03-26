"""
字符串的replace & split
一、概念
- replace：将字符串中的旧字符串替换为新字符串。
- split：将字符串分割成列表。

二、用法
1) replace(old, new[, count])
   - 将字符串中的旧字符串替换为新字符串。
   - 可选参数 count 表示替换的次数。
   - 返回替换后的新字符串。
2) split(sep[, maxsplit])
   - 将字符串分割成列表。
   - maxsplit：指定分割的次数。
   - 不传 sep（即 text.split()）时，按空白字符分割（空格、\t、\n 等）。
   - text.split() 会忽略首尾空白和连续空白，返回 list。
"""
text = "Hello, World! Hello, World! Hello, World!"
# print(text.replace("Hello", "Hi")) # Hi, World! Hi, World! Hi, World! 默认替换所有符合条件的子串
# print(text.replace("Hello", "Hi", 1)) # Hi, World! Hello, World! Hello, World!只替换第一个符合条件的子串，后面的不替换
# print(text.replace("Hello", "Hi", 2)) # Hi, World! Hi, World! Hello, World!只替换前两个符合条件的子串，后面的不替换

print(text.split()) # 默认按空白切分 -> ['Hello,', 'World!', 'Hello,', 'World!', 'Hello,', 'World!']
print(text.split(",")) # 按逗号切分 -> ['Hello', ' World! Hello', ' World! Hello', ' World!']
# print(text.split(",", 1)) # maxsplit=1，只切 1 次 -> ['Hello', ' World! Hello, World! Hello, World!']
# print(text.split(",", 2)) # maxsplit=2，只切 2 次 -> ['Hello', ' World! Hello', ' World! Hello, World!']
# print(text.split(",", 3)) # maxsplit=3，只切 3 次 -> ['Hello', ' World! Hello', ' World! Hello', ' World!']


print(text.__len__()) 
print(len(text))

# 字符串的 join 方法：用指定分隔符把“可迭代对象”中的元素连接成一个新字符串
# 这里相当于在 K、i、n、g 之间插入 "-"，结果是 "K-i-n-g"
print("-".join("King"))

# 需求：把“Hello”变成[H, e, l, l, o]
print(",".join("Hello").split(","))