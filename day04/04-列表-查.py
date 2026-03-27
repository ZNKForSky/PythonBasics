"""
列表查询常用方法速览

1) index()：查询元素第一次出现的索引
   - 用法：列表名.index(元素[, start[, end]]) # “[, start[, end]]” 被中括号括起来的都是可选项
   - 说明：返回元素第一次出现的位置（索引）
   - 注意：元素不存在时会抛出 ValueError

2) count()：统计元素出现次数
   - 用法：列表名.count(元素)
   - 说明：返回元素在列表中的总出现次数
   - 特点：元素不存在时返回 0

3) in：判断元素是否存在
   - 写法：元素 in 列表名
   - 结果：存在为 True，不存在为 False

4) not in：判断元素是否不存在
   - 写法：元素 not in 列表名
   - 结果：不存在为 True，存在为 False
"""
# -------------------- 案例 --------------------
# 示例列表：
skills = ["python", "java", "python", "c++", "python"]

# 1) index：查第一次出现的位置
print(f"skills.index('python'): {skills.index('python')}")      # 0
print(f"skills.index('python', 1): {skills.index('python', 1)}")   # 2（从索引 1 开始找）
# print(f"skills.index('python', 1, 2): {skills.index('python', 1, 2)}")
# 说明：end 位置是“开区间”（不包含 end 本身），因此上面这行会报错：
# ValueError: 'python' is not in list

# 2) count：查出现次数
print(f"skills.count('python'): {skills.count('python')}")      # 3
print(f"skills.count('go'): {skills.count('go')}")          # 0

# 3) in / not in：查是否存在
print(f"java in skills: {'java' in skills}")            # True
print(f"go in skills: {'go' in skills}")              # False
print(f"go not in skills: {'go' not in skills}")          # True

# 4) 常见写法：先判断再取 index，避免报错
if "go" in skills:
    print(f"skills.index('go'): {skills.index('go')}")
else:
    print("列表中没有 go")


# -------------------- 算法题 --------------------
# 统计字符串中某个子串出现的次数
raw_str = "hello world,hello python,hello java,hello c++,hello c#"
sub_str = "hello"

# 思路一：split 分割后，通过片段个数反推子串出现次数
# 说明：当字符串一开始就是分隔符时，split 后的第一个元素会是空字符串 ""
str_list = raw_str.split(sub_str)
# 过滤空字符串，只保留非空片段
str_list = [item for item in str_list if item]  # 空字符串为 False，非空字符串为 True
# 上面列表推导式等价于：
# temp = raw_str.split("hello")   # 先切分，得到类似 ['', ' world,', ...]
# str_list = []
# for item in temp:
#     if item:  # item 不是空字符串才保留
#         str_list.append(item)

print(str_list)
print(len(str_list))

# 思路二：替换子串，然后统计列表中元素的个数
raw_str2 = "hello world,hello python,hello java,hello c++,hello c#"
sub_str2 = "hello"
raw_str2_new = raw_str2.replace(sub_str2, "")
print(raw_str2_new)
# 原字符串与替换后字符串的长度差，除以子串长度，即出现次数
print((len(raw_str2)-len(raw_str2_new))//len(sub_str2))

# 思路三：find() + 切片
print("="*36)
raw_str3 = "hello world,hello python,hello java,hello c++,hello c#"
sub_str3 = "hello"
count = 0
while True:
    index = raw_str3.find(sub_str3)
    print(f"index: {index}")
    if index == -1:
        break
    count += 1
    raw_str3 = raw_str3[index+len(sub_str3):]
    print(f"raw_str3: {raw_str3}")
print(count)
