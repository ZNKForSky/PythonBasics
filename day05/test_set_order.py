"""
验证集合的"无序"特性
"""

print("=" * 50)
print("验证集合的无序性")
print("=" * 50)

# 1. 小整数（看起来有序）
print("\n1. 小整数（可能看起来有序，但这是巧合）")
s1 = {5, 3, 1, 4, 2}
print(f"s1 = {s1}")
print(f"类型: {type(s1)}")

# 2. 大一点的数字
print("\n2. 较大的数字（更容易看出无序）")
s2 = {100, 50, 200, 150, 80, 120, 180}
print(f"s2 = {s2}")

# 3. 字符串（明显无序）
print("\n3. 字符串（明显不按插入顺序）")
s3 = {"banana", "apple", "zebra", "cat", "dog"}
print(f"插入顺序: banana, apple, zebra, cat, dog")
print(f"实际顺序: {s3}")

# 4. 负数和正数混合
print("\n4. 负数和正数混合")
s4 = {-10, 5, -3, 15, -8, 20, -1}
print(f"s4 = {s4}")

# 5. 浮点数
print("\n5. 浮点数")
s5 = {3.14, 1.5, 9.8, 2.7, 5.6, 8.2}
print(f"s5 = {s5}")

# 6. 多次创建同一集合
print("\n6. 多次创建同一集合（在当前Python版本中通常一致）")
for i in range(3):
    s6 = {100, 50, 200, 150, 80}
    print(f"第{i+1}次: {s6}")

# 7. 对比列表（有序）
print("\n7. 对比：列表是有序的")
list1 = [5, 3, 1, 4, 2]
set1 = {5, 3, 1, 4, 2}
print(f"列表: {list1}  ← 始终保持插入顺序")
print(f"集合: {set1}  ← 不保证顺序")

# 8. 实际问题：不能依赖顺序
print("\n8. 实际问题：不能依赖集合顺序")
tasks = {"任务A", "任务B", "任务C", "任务D"}
print(f"任务集合: {tasks}")
print("遍历结果（顺序不确定）:")
for task in tasks:
    print(f"  - {task}")

# 9. 如果需要顺序，应该怎么做？
print("\n9. 需要顺序时的正确做法")
numbers = {5, 3, 1, 4, 2}
print(f"原始集合: {numbers}")
print(f"排序后（升序）: {sorted(numbers)}")
print(f"排序后（降序）: {sorted(numbers, reverse=True)}")

# 10. 哈希值演示（理解为什么小整数看起来有序）
print("\n10. 哈希值演示（小整数的哈希值就是自己）")
for num in [1, 2, 3, 4, 5]:
    print(f"hash({num}) = {hash(num)}")

print("\n大数字的哈希值:")
for num in [100, 500, 1000]:
    print(f"hash({num}) = {hash(num)}")

print("\n字符串的哈希值（看起来随机）:")
for s in ["apple", "banana", "cat"]:
    print(f"hash('{s}') = {hash(s)}")

print("\n" + "=" * 50)
print("结论：")
print("1. 集合'无序'意味着：不保证按插入顺序存储")
print("2. 小整数可能碰巧按数值顺序显示，但这不是保证")
print("3. 永远不要依赖集合的元素顺序")
print("4. 需要顺序时，使用列表或 sorted()")
print("=" * 50)
