"""
列表相关操作介绍

一、概述
- 列表操作一般指：增、删、改、查（也常对应英文 CRUD：Create / Read / Update / Delete），以及常用运算符、内置函数等。
- 本文件只讲其中「增」——向列表里添加元素。

二、列表「增」的常用方法

1) 列表名.append(要添加的对象)
   - 在列表末尾追加「一个」元素；无论传入什么，都当作整体算一个元素。
   - 若传入另一个列表，会把整个子列表当作一个元素追加（形成嵌套列表），不会把子列表里的元素拆开。
   - 与 extend 对比：需要「多一个整体」用 append；需要「把一段序列拆开接在后面」用 extend。

2) 列表名.extend(可迭代对象)
   - 在列表末尾按「逐个元素」追加：会遍历可迭代对象，把每一项依次接到末尾。
   - 若传入列表：把列表里每个元素依次追加（与 append(列表) 不同）。
   - 若传入字符串：按字符逐个追加（与 append(字符串) 不同）。

3) 列表名.insert(索引, 要插入的元素)
   - 在指定下标处插入；该下标及之后的元素依次后移。
   - 若索引大于等于当前列表长度，会在末尾追加（等价于「插到队尾」，不会报错）。

三、补充
- 上述方法都在原列表上修改；append、extend、insert 的返回值均为 None，不要当作「新列表」来接。
"""

# ---------- append：末尾始终只多「一个」元素 ----------
name_list = ["Tom", "Lily", "Rose"]
name_list.append("Jennifer")
print(name_list)  # ['Tom', 'Lily', 'Rose', 'Jennifer']

print("="*36)

# append 传入列表：整段子列表作为一个元素（嵌套）
nested_demo = [1, 2]
nested_demo.append([3, 4])
# (100) 仍是 int，不是元组；单元素元组必须写成 (100,)（逗号不能省）
nested_demo.append((100,))
nested_demo.append(100)
print(nested_demo)  # [1, 2, [3, 4], (100,), 100] → 最后是 int 100，与上一项元组 (100,) 不同
print("="*36)

# ---------- extend：按「序列」逐个追加 ----------
# 传入字符串：按字符拆开追加
name_list2 = ["Tom", "Lily", "Rose"]
name_list2.extend("Smith")
print(name_list2)  # ['Tom', 'Lily', 'Rose', 'S', 'm', 'i', 't', 'h']
print("="*36)

# 传入列表：按元素逐个追加（展开，不嵌套）
name_list3 = ["Tom", "Lily", "Rose"]
name_list3.extend(["Smith", "Jennifer"])
name_list3.extend((100,))  # 同上：(100,) 才是一元组；extend 需要「可迭代」，不能写 extend(100)
print(name_list3)  # [..., 'Smith', 'Jennifer', 100]
print("="*36)

# ---------- insert：在指定下标插入 ----------
name_list4 = ["Tom", "Lily", "Rose"]
name_list4.insert(1, "Smith")
print(name_list4)  # ['Tom', 'Smith', 'Lily', 'Rose']
print("="*36)

# insert 的下标若超出范围，Python 会做「夹紧」处理，不会报错
name_list5 = ["a", "b"]
# 正向下标 ≥ 列表长度：等价于在末尾插入（与 append 效果类似）
name_list5.insert(99, "z")
# 负向下标绝对值过大（比 -len 还小）：会插在列表最前面（等价于插在索引 0）
name_list5.insert(-99, "q")
print(name_list5)  # ['q', 'a', 'b', 'z']
