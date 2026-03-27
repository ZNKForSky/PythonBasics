"""
列表“改”相关常用操作

1) 列表名[索引] = 新值
   - 作用：按索引修改对应元素
   - 注意：索引越界会报 IndexError

2) 列表名.reverse()
   - 作用：原地反转列表元素顺序
   - 特点：直接修改原列表，不返回新列表

3) 列表名.sort(reverse=False/True)
   - 作用：原地排序
   - reverse=False：升序（默认）
   - reverse=True：降序
   - 注意：直接修改原列表，不返回新列表
"""

print("1) 按索引修改元素")
list1 = [10, 20, 30, 10, 30]
print(f"修改前: {list1}")
list1[2] = 300
print(f"修改后: {list1}")  # [10, 20, 300, 10, 30]
# list1[20] = 666  # 索引越界会报错：IndexError
print("=" * 36)

print("2) reverse() 反转列表")
list2 = [10, 20, 30, 10, 30]
print(f"反转前: {list2}")
list2.reverse()
print(f"反转后: {list2}")  # [30, 10, 30, 20, 10]
print("=" * 36)

print("3) sort() 排序（升序）")
list3 = [10, 20, 30, 10, 30]
print(f"排序前: {list3}")
list3.sort()  # 等价于 sort(reverse=False)
print(f"升序后: {list3}")  # [10, 10, 20, 30, 30]
print("=" * 36)

print("4) sort(reverse=True) 排序（降序）")
list4 = [10, 20, 30, 10, 30]
print(f"排序前: {list4}")
list4.sort(reverse=True)
print(f"降序后: {list4}")  # [30, 30, 20, 10, 10]