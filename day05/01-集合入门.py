"""
集合（set）
==================

一、集合是什么
1. 集合是 Python 的一种容器类型，用于存储多个元素。
2. 集合是可变类型（可以增删元素）。
3. 集合的核心特点：
   - 元素无序（不保证存入顺序和取出顺序一致）
   - 元素唯一（自动去重）

二、集合的创建方式
1. 使用花括号（推荐用于有初始值）：
   s = {1, 2, 3}
2. 使用 set()（推荐用于空集合）：
   s = set()
3. 注意：
   - {} 表示空字典，不是空集合
   - 空集合只能写成 set()

三、集合的常见细节
1. 集合中可以放不同类型元素，但开发中建议同类型，便于统一处理。
2. 集合元素必须是“可哈希（不可变）”的数据： # 可哈希 = 不可变 + 能计算哈希值。集合需要这个特性来保证快速查找和自动去重的功能。
   - 可放：整数、字符串、元组（元组里元素也必须可哈希）
   - 不可放：列表、字典、集合
3. 集合没有索引，不支持下标访问，也不支持切片。
   - 错误示例：s[0]、s[1:3]

四、集合的增删查改（常用操作）
1. 增加元素
   - add(x)：添加单个元素
   - update(iterable)：批量添加（可接收列表/元组/集合/字符串/字典等可迭代对象）

2. 删除元素
   - remove(x)：删除指定元素，元素不存在会报错
   - discard(x)：删除指定元素，元素不存在不报错
   - pop()：随机删除并返回一个元素（无序）
   - clear()：清空集合

3. 查询元素
   - in / not in：判断元素是否在集合中
   - len(s)：集合元素个数

4. 修改元素
   - 集合元素本身不能“按位置修改”（因为无索引）
   - 通常通过“先删后加”实现逻辑上的修改

五、集合的遍历
for item in s:
    print(item)

六、集合运算（高频）
1. 交集：A & B 或 A.intersection(B)
2. 并集：A | B 或 A.union(B)
3. 差集：A - B 或 A.difference(B)
4. 对称差集：A ^ B 或 A.symmetric_difference(B)
5. 子集判断：A <= B 或 A.issubset(B)
6. 超集判断：A >= B 或 A.issuperset(B)
7. 无交集判断：A.isdisjoint(B)

七、典型应用场景
1. 列表去重：
   nums = [1, 2, 2, 3, 3, 3]
   result = list(set(nums))
2. 成员快速判断（速度通常优于列表）：
   white_list = {"alice", "bob", "tom"}
   if "alice" in white_list:
       print("允许访问")
3. 计算共同好友、共同标签（交集运算）

八、小结
1. 记住集合两大特征：无序、唯一。
2. 记住空集合写法：set()。
3. 记住集合不支持索引和切片。
4. 需要去重或做集合运算时，优先考虑 set。
"""

# ============== 代码示例 ==============

# # 一、集合的创建
# print("=" * 36)
# print("一、集合的创建")
# print("=" * 36)

# # 方式1：使用花括号
# s1 = {1, 2, 3, 4, 5}
# print(f"s1 = {s1}")
# print(f"s1 的类型: {type(s1)}")

# # 方式2：使用 set()
# s2 = set()
# print(f"空集合 s2 = {s2}")
# print(f"s2 的类型: {type(s2)}")

# # 重要：{} 是空字典，不是空集合
# empty_dict = {}
# print(f"empty_dict = {empty_dict}, 类型: {type(empty_dict)}")

# # 集合自动去重
# s3 = {1, 2, 2, 3, 3, 3, 4, 5}
# print(f"自动去重: {s3}")

# # 集合无序（顺序不保证）
# s4 = {258, 323, 651, 254, 1000}
# print(f"集合无序: {s4}")
# print(hash(258))
# print(hash(323))
# print(hash(651))
# print(hash(254))
# print(hash(1000))

# print()

# # 二、集合元素类型限制
# print("=" * 36)
# print("二、集合元素类型限制")
# print("=" * 36)

# # 可以放整数、字符串、元组
# s5 = {1, "hello", (1, 2), 3.14}
# print(f"混合类型集合: {s5}")

# # 不能放列表、字典、集合（不可哈希）
# # s6 = {1, 2, [3, 4]}  # 报错：TypeError: unhashable type: 'list'
# # s7 = {1, 2, {"a": 1}}  # 报错：TypeError: unhashable type: 'dict'

# # 开发中建议同类型
# user_ids = {101, 102, 103, 104}
# print(f"同类型集合: {user_ids}")

# print()

# # 三、集合不支持索引和切片
# print("=" * 36)
# print("三、集合不支持索引和切片")
# print("=" * 36)

# s8 = {10, 20, 30, 40, 50}
# # print(s8[0])  # 报错：TypeError: 'set' object is not subscriptable
# # print(s8[1:3])  # 报错：TypeError: 'set' object is not subscriptable
# print(f"集合 {s8} 不支持索引访问")

# print()
  
# 四、集合的增加操作
print("=" * 36)
print("四、集合的增加操作")
print("=" * 36)

# add() - 添加单个元素
fruits = {"apple", "banana"}
# print(f"初始集合: {fruits}")
# fruits.add("orange")
# print(f"add('orange') 后: {fruits}")
# fruits.add("apple")  # 添加已存在元素，无效果
# print(f"add('apple') 后（无变化）: {fruits}")

# # update() - 批量添加：传入列表、集合、字符串、字典等任意可迭代对象
# fruits.update(["grape", "mango"])
# print(f"update(['grape', 'mango']) 后: {fruits}")
# fruits.update({"kiwi", "peach"})
# print(f"update({{'kiwi', 'peach'}}) 后: {fruits}")
# fruits.update("xy")  # 字符串按字符迭代，每个字符作为一个元素加入
# print(f"update('xy') 后: {fruits}")
# fruits.update({"pear": 1, "lemon": 2, "orange": 3})
# print(f"update({{'pear': 1, 'lemon': 2, 'orange': 3}}) 后: {fruits}")

# # print()

# # 五、集合的删除操作
# print("=" * 36)
# print("五、集合的删除操作")
# print("=" * 36)

# numbers = {1, 2, 3, 4, 5}
# print(f"初始集合: {numbers}")

# # remove() - 删除指定元素，不存在会报错
# numbers.remove(3)
# print(f"remove(3) 后: {numbers}")
# # numbers.remove(10)  # 报错：KeyError: 10

# # discard() - 删除指定元素，不存在不报错
# numbers.discard(4)
# print(f"discard(4) 后: {numbers}")
# numbers.discard(10)  # 不报错
# print(f"discard(10) 后（不存在，无影响）: {numbers}")

# # pop() - 随机删除并返回一个元素
# removed = numbers.pop()
# print(f"pop() 删除了: {removed}, 剩余: {numbers}")

# # clear() - 清空集合
# numbers_copy = {1, 2, 3}
# numbers_copy.clear()
# print(f"clear() 后: {numbers_copy}")

# print()

# # 六、集合的查询操作
# print("=" * 36)
# print("六、集合的查询操作")
# print("=" * 36)

# colors = {"red", "green", "blue"}
# print(f"集合: {colors}")

# # in / not in
# print(f"'red' in colors: {'red' in colors}")
# print(f"'yellow' in colors: {'yellow' in colors}")
# print(f"'yellow' not in colors: {'yellow' not in colors}")

# # len()
# print(f"len(colors): {len(colors)}")

# print()

# # 七、集合的遍历
# print("=" * 36)
# print("七、集合的遍历")
# print("=" * 36)

# cities = {"北京", "上海", "广州", "深圳"}
# print("遍历集合:")
# for city in cities:
#     print(f"  - {city}")

# print()

# # 八、集合运算（重点）
# print("=" * 36)
# print("八、集合运算")
# print("=" * 36)

# A = {1, 2, 3, 4, 5}
# B = {4, 5, 6, 7, 8}
# print(f"集合 A: {A}")
# print(f"集合 B: {B}")
# print()

# # 1. 交集（共同元素）
# print(f"交集 A & B: {A & B}")
# print(f"交集 A.intersection(B): {A.intersection(B)}")
# print()

# # 2. 并集（所有元素）
# print(f"并集 A | B: {A | B}")
# print(f"并集 A.union(B): {A.union(B)}")
# print()

# # 3. 差集（A 有 B 没有）
# print(f"差集 A - B: {A - B}")
# print(f"差集 A.difference(B): {A.difference(B)}")
# print(f"差集 B - A: {B - A}")
# print()

# # 4. 对称差集（只在一个集合中的元素）
# print(f"对称差集 A ^ B: {A ^ B}")
# print(f"对称差集 A.symmetric_difference(B): {A.symmetric_difference(B)}")
# print()

# # 5. 子集判断
# C = {1, 2, 3}
# D = {1, 2, 3, 4, 5}
# print(f"集合 C: {C}")
# print(f"集合 D: {D}")
# print(f"C 是 D 的子集 (C <= D): {C <= D}")
# print(f"C.issubset(D): {C.issubset(D)}")
# print()

# # 6. 超集判断
# print(f"D 是 C 的超集 (D >= C): {D >= C}")
# print(f"D.issuperset(C): {D.issuperset(C)}")
# print()

# # 7. 无交集判断
# E = {1, 2, 3}
# F = {4, 5, 6}
# print(f"集合 E: {E}")
# print(f"集合 F: {F}")
# print(f"E 和 F 无交集: {E.isdisjoint(F)}")

# print()

# # 九、典型应用场景
# print("=" * 36)
# print("九、典型应用场景")
# print("=" * 36)

# # 场景1：列表去重
# print("场景1：列表去重")
# scores = [85, 92, 78, 85, 90, 78, 92, 88]
# print(f"原列表: {scores}")
# unique_scores = list(set(scores))
# print(f"去重后: {unique_scores}")
# # 如果需要保持顺序，可以这样做
# unique_scores_ordered = []
# for score in scores:
#     if score not in unique_scores_ordered:
#         unique_scores_ordered.append(score)
# print(f"去重且保持顺序: {unique_scores_ordered}")
# print()

# # 场景2：成员快速判断
# print("场景2：成员快速判断")
# admin_users = {"alice", "bob", "charlie"}
# current_user = "alice"
# if current_user in admin_users:
#     print(f"{current_user} 是管理员，允许访问")
# else:
#     print(f"{current_user} 不是管理员，拒绝访问")
# print()

# # 场景3：计算共同好友
# print("场景3：计算共同好友")
# zhang_friends = {"李四", "王五", "赵六", "孙七"}
# wang_friends = {"赵六", "孙七", "周八", "吴九"}
# common_friends = zhang_friends & wang_friends
# print(f"张三的好友: {zhang_friends}")
# print(f"王五的好友: {wang_friends}")
# print(f"共同好友: {common_friends}")
# print()

# # 场景4：标签筛选
# print("场景4：标签筛选")
# required_skills = {"Python", "SQL"}
# candidate_skills = {"Python", "Java", "SQL", "Git"}
# if required_skills <= candidate_skills:
#     print(f"候选人技能 {candidate_skills} 满足要求 {required_skills}")
# else:
#     missing = required_skills - candidate_skills
#     print(f"候选人缺少技能: {missing}")

# print()
# print("=" * 36)
# print("集合示例演示完毕")
# print("=" * 36)