"""
深入理解集合的"无序"
"""

print("=" * 60)
print("理解集合的'无序'：固定但不按插入顺序")
print("=" * 60)

# ===== 示例1：集合 vs 列表 =====
print("\n【示例1】集合 vs 列表：插入顺序对比")
print("-" * 60)

# 列表：保持插入顺序
list1 = [258, 323, 651, 254, 1000]
print(f"列表插入顺序: {list1}")
print(f"列表打印结果: {list1}  # 完全一致！")

# 集合：不保持插入顺序
set1 = {258, 323, 651, 254, 1000}
print(f"\n集合插入顺序: 258, 323, 651, 254, 1000")
print(f"集合打印结果: {set1}  # 不一致！")
print(f"多次打印：")
for i in range(5):
    print(f"  第{i+1}次: {set1}  # 固定，但不是插入顺序")

# ===== 示例2：为什么顺序是固定的？ =====
print("\n" + "=" * 60)
print("【示例2】为什么顺序是固定的？（哈希值决定）")
print("-" * 60)

numbers = [258, 323, 651, 254, 1000]
print("每个数字的哈希值：")
for num in numbers:
    print(f"  hash({num:4d}) = {hash(num):4d}")

print(f"\n集合 {set1}")
print("解释：哈希值决定了元素在内部存储的位置，")
print("      相同的数据 → 相同的哈希值 → 相同的存储位置 → 固定的遍历顺序")

# ===== 示例3：不同数据，不同顺序 =====
print("\n" + "=" * 60)
print("【示例3】不同的数据 → 不同的顺序")
print("-" * 60)

set_a = {1, 2, 3, 4, 5}
set_b = {10, 20, 30, 40, 50}
set_c = {100, 200, 300, 400, 500}
set_d = {"apple", "banana", "cat", "dog"}

print(f"set_a = {set_a}")
print(f"set_b = {set_b}")
print(f"set_c = {set_c}")
print(f"set_d = {set_d}  # 字符串顺序看起来更'乱'")

# ===== 示例4：集合运算后顺序可能改变 =====
print("\n" + "=" * 60)
print("【示例4】集合运算后，顺序可能不同")
print("-" * 60)

A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}

print(f"集合 A: {A}")
print(f"集合 B: {B}")
print(f"A | B (并集): {A | B}  # 注意顺序")
print(f"A & B (交集): {A & B}")
print(f"A - B (差集): {A - B}")

# ===== 示例5：关键理解：不能依赖顺序 =====
print("\n" + "=" * 60)
print("【示例5】为什么不能依赖集合顺序？")
print("-" * 60)

print("\n原因1：不同Python版本可能顺序不同")
print("  - Python 3.5 和 Python 3.10 的集合内部实现可能不同")

print("\nreason 2：哈希随机化（安全特性）")
print("  - Python启动时可能使用不同的哈希种子")
print("  - 为了防止哈希碰撞攻击")

print("\n原因3：语言规范不保证")
print("  - Python官方文档说明：集合是无序的")
print("  - 即使现在固定，未来版本可能改变")

# ===== 示例6：实际开发中的陷阱 =====
print("\n" + "=" * 60)
print("【示例6】实际开发中的陷阱")
print("-" * 60)

user_ids = {1001, 1002, 1003, 1004, 1005}
print(f"用户ID集合: {user_ids}")

print("\n[错误做法]")
print("   获取'第一个'用户ID（不可靠）")
# first_user = list(user_ids)[0]
print(f"   list(user_ids)[0] 的结果可能不同！")

print("\n[正确做法]")
print("   方案1：如果需要顺序，使用列表")
user_ids_list = [1001, 1002, 1003, 1004, 1005]
print(f"   列表: {user_ids_list}")

print("   方案2：如果需要排序，明确排序")
user_ids_sorted = sorted(user_ids)
print(f"   排序: {user_ids_sorted}")

print("   方案3：如果只需判断存在，用集合")
print(f"   1003 in user_ids: {1003 in user_ids}  # 这才是集合的正确用法")

# ===== 示例7：用遍历顺序证明 =====
print("\n" + "=" * 60)
print("【示例7】遍历顺序与插入顺序对比")
print("-" * 60)

fruits = {"banana", "apple", "cherry", "date", "elderberry"}
print(f"集合: {fruits}")
print("插入顺序: banana → apple → cherry → date → elderberry")
print("遍历顺序:")
for i, fruit in enumerate(fruits, 1):
    print(f"  {i}. {fruit}")
print("# 注意：遍历顺序 != 插入顺序")

# ===== 总结 =====
print("\n" + "=" * 60)
print("【总结】")
print("=" * 60)
print("""
1. "无序" = 不保证插入顺序，而不是随机乱序
2. 同一集合在同一程序中顺序通常固定（实现细节）
3. 但顺序由哈希值决定，不是插入顺序
4. 不同数据、不同版本、不同运行环境，顺序可能不同
5. 永远不要写依赖集合顺序的代码！

记住：集合的优势是 去重 和 快速查找，不是 顺序存储
      需要顺序时，请使用 列表 或 sorted()
""")
print("=" * 60)
