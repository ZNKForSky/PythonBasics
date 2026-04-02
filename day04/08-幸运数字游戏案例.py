"""
幸运数字 6（课堂小案例）

需求简述：
- 用户输入一个正整数 n（例如 8）。
- 生成列表 numbers，元素为 1～n 的连续整数。
- 从中找出「幸运数字」：能被 6 整除的数，依次放入新列表 lucky。
- 最后打印 numbers 与 lucky。

涉及知识点：input、int、range、列表 append、取余运算 %
"""

# 1～n 的完整序列
numbers = []
# 从 numbers 里筛出的「幸运数字」（能被 6 整除）
lucky = []

input_number = int(input("请您输入一个正整数（必须大于 0）："))

for i in range(1, input_number + 1):
    numbers.append(i)
    if i % 6 == 0:
        lucky.append(i)

print(f"numbers: {numbers}")
print(f"lucky: {lucky}")

# 推导式
numer_list = [
    number
    for number in range(
        1, input_number=int(input("请您输入一个正整数（必须大于 0）：")) + 1
    )
]
print(f"numbers: {numer_list}")
lucky_list = [item for item in numer_list if item % 6 == 0]
print(f"lucky: {lucky_list}")
