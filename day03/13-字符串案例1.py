"""
案例1:输入1个字符串,打印所有偶数位上的字符.例如:下标是0,2,4,6,8,10...
例如:输入"Hello",打印"Hlo"
"""

text = input("请输入一个字符串:")
# 循环内不换行；循环结束后再换行，避免「最后一个字符下标是奇数」时永远走不到 i==len-1 而不换行
for i in range(0, len(text), 2):
    # print(text[i], end="" if i != len(text) - 1 else "\n")
    print(text[i], end="")
print()

"""
案例2:输入1个字符串,打印所有奇数位上的字符.例如:下标是1,3,5,7,9,11...
例如:输入"Hello",打印"eol"
"""
text = input("请输入一个字符串:")
for i in range(1, len(text), 2):
    print(text[i], end="")
print()