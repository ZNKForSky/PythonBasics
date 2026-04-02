"""
字典的 CRUD 操作

一、概述
- 字典(dict) 也是容器类型，用“键值对”存储数据: key -> value。
- 典型场景: 表示某个对象的属性集合，如一个学生的学号、姓名、年龄等。
- 与列表对比: 列表按“位置”(下标) 取值，字典按“键”取值。

二、常见操作总览(CRUD)
- C(Create, 增): 新增键值对 -> d[key] = value / update / setdefault
- R(Read, 查): 通过键取值 -> d[key] / d.get(key)
- U(Update, 改): 给已有键重新赋值 -> d[key] = new_value
- D(Delete, 删): del / pop / popitem / clear
"""

# -------------------- 案例1：创建与读取（C / R） --------------------
# print("1) 创建字典与读取(C / R)")
# student = {
#     "id": 9527,
#     "name": "Luffy",
#     "age": 18,
# }
# # print(f"完整字典: {student}")
# print(f"通过 key 'name' 读取: {student['name']}")
# print(f"通过 get 读取存在的 key: {student.get('age')}")
# print(f"通过 get 读取不存在的 key,返回: {student.get('gender')}")
# print(f"通过 get 读取不存在的 key,返回默认值: {student.get('gender', '未知')}")
# print("=" * 36)

# -------------------- 案例2：新增与修改（C / U） --------------------
# print("2) 新增与修改(C / U)")
# user = {"name": "Honey"}
# print(f"初始 user: {user}")

# 新增：给不存在的 key 赋值，就是「新增」
# user["age"] = 17
# print(f"新增 age 后: {user}")

# 修改：给已有的 key 重新赋值，就是「修改」
# user["age"] = 21
# print(f"修改 age 后: {user}")

# 批量更新：update 可以一次性合并多个键值对
# user.update({"city": "Beijing", "vip": True})
# print(f"update 批量更新后: {user}")
# print("=" * 36)

# -------------------- 案例3：删除（D） --------------------
# print("3) 删除键值对（D）")
info = {"name": "Lily", "age": 19, "city": "Shanghai"}
# print(f"初始 info: {info}")

# del 按 key 删除（若 key 不存在会报错）
# del info["city"]
# print(f"del 删除 city 后: {info}")
# del info['gender'] # 报错: KeyError: 'gender'

# pop 按 key 删除并返回值（可选默认值）
# age = info.pop("age")
# print(f"pop 删除 age,返回的值: {age}")
# print(f"删除 age 后的 info: {info}")
# gender = info.pop("gender") # 报错: KeyError: 'gender'
# gender = info.pop("gender","unknown") # 返回: unknown
# print(f"pop 删除 gender,返回的值: {gender}")
# print(f"删除 gender 后的 info: {info}")

# popitem 删除「最后一个」键值对（3.7+ 为插入有序）
# info["gender"] = "female"
# info["score"] = 95
# last_item = info.popitem()
# print(f"popitem 删除的键值对: {last_item}")
# print(f"popitem 后的 info: {info}")

# # clear 清空所有键值对
# info.clear()
# print(f"clear 清空后: {info}")

# # del 字典名 → 从内存中删除整个字典
# del info
# # print(f"info:{info}") # 编译时报错：undefined-name 运行时报错：NameError: name 'info' is not defined
# print("=" * 36)

# -------------------- 案例4：遍历（常见写法） --------------------
# print("4) 遍历字典(keys / values / items)")
person = {"name": "Rose", "age": 20, "city": "Guangzhou"}

# print("4.1 直接 for in 字典(遍历 key)")
# for key in person:
#     print(f"key = {key}, value = {person[key]}")  
# print("-" * 36)

# print("4.2 遍历 keys()")
# keys = person.keys()
# print(keys)
# print(type(keys))
# for key in person.keys():
#     print(f"key = {key}, value = {person[key]}")
# print("-" * 36)

# print("4.3 遍历 values()")
# for value in person.values():
#     print(f"value = {value}")
# print("-" * 36)

# print("4.4 遍历 items() 一次拿到 (key, value)")
for key, value in person.items(): # items() 提供键值对元组，for key, value 是“边遍历边拆包”
    print(f"key = {key}, value = {value}")
# print("=" * 36)

# # -------------------- 案例5：字典常用函数与运算 --------------------
print("5) len / in / not in")
scores = {"语文": 90, "数学": 95, "英语": 88}
print(f"字典长度 len(scores) = {len(scores)}")
print(f"'数学' in scores: {'数学' in scores}")      # 判断 key 是否存在
print(f"'物理' not in scores: {'物理' not in scores}")