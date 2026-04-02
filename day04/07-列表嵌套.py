"""
列表嵌套

一、概念
- 列表的元素本身还可以是列表，称为「嵌套列表」或「二维列表」。
- 形象理解：外层列表像「多行」，内层列表像「每一行里的多个格子」。

二、访问元素（双重下标）
- 写法：外层列表[行索引][列索引]
- 先取外层的一个元素（得到内层列表），再对内层列表取下标。
- 注意：索引同样从 0 开始；越界会报 IndexError。

三、遍历嵌套列表
- 外层 for：每次拿到「一整行」（内层列表）。
- 内层 for：对当前这一行逐个取出元素。
- 若某一行不是列表（例如混入了数字），内层就不能再按「列表」去遍历，需另做判断（进阶）。

四、和「一维列表」对比
- 一维：data[i]
- 二维：matrix[i][j]（先 i 后 j，顺序不要写反）
"""

import random

# -------------------- 案例1 --------------------
name_list = [
    ["小明", "小红", "小绿"],
    ["Tom", "Lily", "Rose"],
    ["张三", "李四", "王五"],
]

# 1) 整体结构：先看「有几行」、每行「有几个元素」
print("1) 嵌套列表长什么样")
print(f"外层列表（3 行）: {name_list}")
print(f"第 1 行（索引 0）: {name_list[0]}")
print(f"第 3 行（索引 2）: {name_list[2]}")
print("=" * 36)

# 2) 双重下标：取「第几行、第几个」
print("2) 双重下标访问")
print(f"name_list[2][2] → 第 3 行、第 3 个: {name_list[2][2]}")  # 王五
print(f"name_list[0][1] → 第 1 行、第 2 个: {name_list[0][1]}")  # 小红
print("=" * 36)

# 3) 双层 for：按「先逐行、再逐格」打印
print("3) 双层 for 遍历（每行结束打一条分割线）")
for row in name_list:
    for item in row:
        print(item)
    print("=" * 36)

# 4) 课堂追问（注释）：若想带「第几行第几列」一起打印，可用 enumerate（进阶）
# for i, row in enumerate(name_list):
#     for j, item in enumerate(row):
#         print(f"({i}, {j}) {item}")

# -------------------- 案例2 --------------------
"""
需求:
已知有三个教室,格式为:class_list=[[],[],[],[],
只有有8名教师,格式为:name_list=[1,2,3...]
请用所学实现,把8名教师随机分配到上述的3个教室中.
涉及到的知识点:列表嵌套,随机数,循环,append()...
"""
class_list = [[],[],[]]
name_list = ["张三","李四","王五","赵六","孙七","周八","吴九","郑十"]

for name in name_list:
    class_list[random.randint(0,2)].append(name)
print(class_list)