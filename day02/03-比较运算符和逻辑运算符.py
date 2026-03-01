"""
Python 运算符详解

1. 比较运算符
   - 作用: 比较大小或是否相等，结果必为 bool (True/False)。
   - 符号: 
     >   (大于)      <   (小于)
     >=  (大于等于)  <=  (小于等于)
     ==  (等于)      !=  (不等于)
   - 注意: 不要混淆 '=' (赋值) 和 '==' (比较)。

2. 逻辑运算符
   - 作用: 用于多条件判断。
   - 分类:
     and (与): 有 False 则整体为 False (一假即假)。
     or  (或): 有 True  则整体为 True  (一真即真)。
     not (非): 取反 (True变False, False变True)。
     
   - 数字操作技巧:
     Python 中，0 为 False，非 0 为 True。
     例如: not 0  -> 结果为 True
           10 or 5 -> 结果为 10 (因为10是True, 短路返回)
"""
# ---- 比较运算符演示 ----
a, b = 7, 3
print("比较运算符示例:")
print(f"{a} >  {b}  -> {a > b}")     # True
print(f"{a} <  {b}  -> {a < b}")     # False
print(f"{a} >= {b}  -> {a >= b}")    # True
print(f"{a} <= {b}  -> {a <= b}")    # False
print(f"{a} == {b}  -> {a == b}")    # False
print(f"{a} != {b}  -> {a != b}")    # True

# ---- 逻辑运算符演示 ----
x, y = True, False
print("\n逻辑运算符示例:")
print(f"x and y -> {x and y}")       # False
print(f"x or  y -> {x or y}")        # True
print(f"not x   -> {not x}")         # False

# 数字作为布尔值使用
print("\n数字逻辑运算:")
print("0 and 5 ->", 0 and 5)         # 0 (短路返回第一个False)
print("10 or 5 ->", 10 or 5)         # 10 (短路返回第一个True)
print("not 0   ->", not 0)           # True
# None 作为布尔值
print("bool(None) ->", bool(None))   # False