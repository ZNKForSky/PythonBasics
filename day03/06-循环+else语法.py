"""
循环+else语法:
概述:
else语句除了可以和if语句结合使用外,还可以和循环一起使用
格式:
while或者for循环:
    循环体
else:
    语句体
执行特点:
1.只要循环是正常退出的,就一定会执行 else中的内容.
2.循环正常退出指的是非break的方式跳出.
3.大白话:只要循环不是break方式跳出的,就会走else的内容,否则不执行else的内容

职场比喻版（最容易理解）
核心概念：把 else 比作 “全勤奖”。
循环体：是你的上班过程。
break：是中途辞职/被开除。
else：是年终奖。
口诀：
只要没有中途“辞职”（break），坚持干到最后，就能拿到“年终奖”（else）。
（注：请假（continue）不算辞职，不影响拿奖。）
"""
# 场景 1：break 打断，else 不执行
print("--- 测试 1: 有 break ---")
for i in range(1, 5):
    if i == 3:
        print("遇到 3 了，break 中断！")
        break
else:
    print("我是 else (这句不会打印)")

# 场景 2：全程无 break，else 执行
print("\n--- 测试 2: 无 break ---")
for i in range(1, 5):
    if i == 99: # 永远不成立
        break
else:
    print("循环顺利跑完，我是 else (这句会打印！)")
