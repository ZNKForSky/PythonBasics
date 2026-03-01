"""
三元表达式 (一行搞定 if-else):

1. 场景:
   当你只想根据条件给变量赋值时，用它最方便。

2. 对比:
   [普通写法]              [三元表达式写法]
   if a > b:              res = a if a > b else b
       res = a      ==>
   else:                  (翻译: 结果是a，如果a>b的话；否则结果是b)
       res = b

3. 核心口诀:
   "真"在左，"假"在右，条件夹中间。
"""

# 案例实操
a, b = 10, 32
result = "a大" if a > b else "b大"
print(result)

# 三个整数的最大值
c, d, e = 100, 600, 300
max_value = (c if c >= e else e) if c >= d else (d if d >= e else e)
print(max_value)
