"""
列表删除元素常用方式

1) del 列表名
   - 作用：删除整个列表变量（从内存中移除变量绑定）
   - 结果：后续再访问该变量会报 NameError

2) del 列表名[索引]
   - 作用：按索引删除单个元素
   - 注意：索引越界会报 IndexError

3) 列表名.clear()
   - 作用：清空列表所有元素
   - 结果：列表对象仍存在，只是变为空列表 []

4) 列表名.remove(元素值)
   - 作用：按值删除，删除“第一次出现”的该元素
   - 注意：元素不存在会报 ValueError

5) 列表名.pop([索引])
   - 作用：按索引弹出并返回元素；不传索引默认弹出最后一个
   - 注意：空列表上 pop 会报 IndexError
"""

print("1) del 列表名[索引]")
names = ["Tom", "Lily", "Rose", "Jack"]
print(f"删除前: {names}")
del names[1]  # 删除索引 1 对应的元素 Lily
print(f"删除后: {names}")  # ['Tom', 'Rose', 'Jack']
print("=" * 36)

print("2) clear() 清空列表")
nums = [1, 2, 3, 4]
print(f"清空前: {nums}")
nums.clear()
print(f"清空后: {nums}")  # []
print("=" * 36)

print("3) remove() 按值删除第一次出现项")
skills = ["python", "java", "python", "c++"]
print(f"删除前: {skills}")
skills.remove("python")
# skills.remove("kotlin") # 移除列表中没有的元素，会报错：ValueError: list.remove(x): x not in list
print(f"删除后: {skills}")  # ['java', 'python', 'c++']
print("=" * 36)

print("4) pop() 弹出元素并返回")
colors = ["red", "green", "blue", "black"]
print(f"弹出前: {colors}")
last_color = colors.pop()      # 默认弹出最后一个
first_color = colors.pop(0)    # 弹出索引 0
print(f"默认弹出: {last_color}")   # black
print(f"按索引弹出: {first_color}")  # red
print(f"弹出后: {colors}")  # ['green', 'blue']
print("=" * 36)

# 5) del 列表名：演示放在最后，避免影响前面示例
print("5) del 列表名")
temp_list = [10, 20, 30]
print(f"删除前: {temp_list}")
del temp_list
print("temp_list 已删除（再次访问会触发 NameError）")
# print(temp_list)  # del temp_list 后变量名已被删除，再访问 temp_list 必然触发 NameError（对应静态检查就是 Undefined name）