"""
容器类型的公共运算符
==================================

本文件围绕 Python 中常见的五种容器类型,说明哪些运算符在多种类型上“通用”,
以及哪些类型有各自专用的写法。

一、五种常见容器类型(复习）
   字符串 str、列表 list、元组 tuple、字典 dict、集合 set。

二、运算符总览(注意：下面说的是「运算符」,不是「方法」）
   - 教材里若写「方法介绍」却列的是 +、*、in,容易混淆：
     「方法」一般指 obj.method() 这种写法;+、*、in 属于运算符。

   ┌──────────┬────────────────────────────┬────────────────────────────────────────┐
   │ 运算符   │ 描述                       │ 支持的容器类型(本课常见用法）         │
   ├──────────┼────────────────────────────┼────────────────────────────────────────┤
   │ +        │ 合并(拼接）               │ 字符串、列表、元组                     │
   │ *        │ 重复(复制）               │ 字符串、列表、元组(右侧必须是整数）   │
   │ in       │ 成员是否在                 │ 字符串、列表、元组、字典、集合         │
   │ not in   │ 成员是否不在               │ 字符串、列表、元组、字典、集合         │
   └──────────┴────────────────────────────┴────────────────────────────────────────┘

   【对常见表格的修正】
   1. 若表格里 in / not in 只写了「字符串、列表、元组、字典」而漏了集合,
      应补上「集合」。集合对成员判断非常常用,且平均时间复杂度优于列表。
   2. 对字典使用 in / not in 时,判断的是「键 key」是否存在,不是「值 value」。
      例: d = {"a": 1},则 "a" in d 为 True,1 in d 一般为 False。

三、为什么 +、* 不适用于 dict 与 set:
   - Python 里为 str、list、tuple 定义了「序列拼接」语义的 + 与「重复」语义的 *;
   - dict 和 set 没有实现这种「+ 拼接」;集合的「合并」在数学上用并集,语言里用
     运算符 |(或 union),而不是 +。
   - 字典在 Python 3.9+ 可以用 | 合并两个字典(后面的键覆盖前面的同名键）,
     这与「用 + 拼列表」是不同设计,不要混为一谈。

四、小结
   - 公共运算符: in / not in 五种容器都能用(字典判键）。
   - 序列式合并与重复：+、* 主要用于 str、list、tuple。
   - 集合并集: A | B;字典合并(Python 3.9+): d1 | d2。
"""

# ============== 代码演示 ==============

# print("=" * 36)
# print("一、+ 合并(仅 str / list / tuple）")
# print("=" * 36)

# print("aa" + "bb")
# print([1, 2, 3] + [4, 5, 6] + ["a", "b"])
# print((1, 2, 3) + ("a", "b"))

# 集合、字典没有「+ 拼接」语义,会报错：
# print({1, 2, 3} + {3, 4})       # TypeError: unsupported operand type(s) for +: 'set' and 'set'
# print({"a": 1} + {"b": 2})        # TypeError: unsupported operand type(s) for +: 'dict' and 'dict'

# print()
# print("集合并集：用 |,不是 +")
# print({1, 2, 3} | {3, 4, 5})

# print()
# print("字典合并(Python 3.9+）：用 |")
# d1 = {"name": "张三", "age": 23}
# d2 = {"name": "李四", "address": "北京"}
# print(d1 | d2)  # 同名键 "name" 以右侧为准，概念上类似：先展开 d1，再展开 d2，后面的键覆盖前面的

# print()
# print("=" * 36)
# print("二、* 重复(仅 str / list / tuple）")
# print("=" * 36)

# print("-" * 28)
# print([1, 2, 3] * 2)
# print(('a', 'b', 'c') * 2)

# print({1, 2, 3} * 2)   # TypeError: unsupported operand type(s) for *: 'set' and 'int'
# print({"a": 1} * 2)    # TypeError: unsupported operand type(s) for *: 'dict' and 'int'

# print()
# print("=" * 36)
# print("三、in / not in(五种容器都支持）")
# print("=" * 36)

# print("'a' in 'abc':", "a" in "abc")
# print("2 in [1, 2, 3]:", 2 in [1, 2, 3])
# print("2 in (1, 2, 3):", 2 in (1, 2, 3))

# print()
# print("字典：in 判断的是键,不是值")
# d = {"name": "张三", "age": 23}
# print('"name" in d:', "name" in d)
# print('"张三" in d:', "张三" in d)  # False,因为 "张三" 是值不是键

# print()
# print("集合：成员判断")
# s = {"apple", "banana"}
# print('"apple" in s:', "apple" in s)

# print()
# print("=" * 36)
# print("演示结束")
# print("=" * 36)
