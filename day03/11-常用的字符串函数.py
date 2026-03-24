"""
字符串常用函数（定位类）：find、index、rfind、rindex

一、概念
- 可以把字符串函数理解为 Python 已经写好的“工具”。
- 我们调用函数并传入参数，函数处理后会返回结果。

二、这 4 个函数的共同点
- 都用于“查找子串在字符串中的位置”（返回索引）。
- 都支持可选区间参数：start、end。
- 区间规则是“左闭右开”：[start, end)。

三、区别（最重要）
1) find(sub[, start[, end]])
   - 从左到右找第一次出现的位置。
   - 找不到返回 -1（不会报错）。

2) index(sub[, start[, end]])
   - 用法和 find 一样，也是从左到右找第一次。
   - 找不到会抛出 ValueError（会报错）。

3) rfind(sub[, start[, end]])
   - 从右到左找，返回“最后一次出现”的位置。
   - 找不到返回 -1（不会报错）。

4) rindex(sub[, start[, end]])
   - 用法和 rfind 一样，找最后一次出现。
   - 找不到会抛出 ValueError（会报错）。
"""

text = "banana bandana"

print("原字符串:", text)

# 1) 基础查找：返回子串“开始位置”的索引
print("find('ana'):", text.find("ana"))      # 1（第一次出现，返回起始索引）
print("rfind('ana'):", text.rfind("ana"))    # 11（最后一次出现，返回起始索引）

# 2) 找不到：find / rfind 返回 -1
print("find('xyz'):", text.find("xyz"))      # -1（找不到）
print("rfind('xyz'):", text.rfind("xyz"))    # -1（找不到）

# 3) 区间查找：[start, end)，返回仍是原字符串中的“全局索引”
print("find('ana', 2, 10):", text.find("ana", 2, 10))   # 3（在 text[2:10] 内第一次出现）
print("rfind('ana', 2, 10):", text.rfind("ana", 2, 10)) # 3（在 text[2:10] 内最后一次出现）

# index / rindex 找不到会报错，建议配合 try 使用
try:
    print("index('xyz'):", text.index("xyz"))
except ValueError as e:
    print("index('xyz') 报错:", e)

try:
    print("rindex('xyz'):", text.rindex("xyz"))
except ValueError as e:
    print("rindex('xyz') 报错:", e)