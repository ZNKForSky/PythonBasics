"""
需求: 使用for循环实现99乘法表
"""

print("------------------------------实现方式一------------------------------")
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{j}x{i}={i*j}", end="\t")
        if i <= j:
            break
    print()

print("------------------------------实现方式二------------------------------")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}x{i}={i*j}", end="\t")
    print()
