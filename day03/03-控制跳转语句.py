"""
循环控制语句 (break vs continue):

1. 场景设定: 
   把循环比作"天天上班"。

2. break (辞职):
   - 含义: 彻底不干了，直接走人。
   - 效果: 立即终止整个循环，后续的循环都不跑了。

3. continue (请假):
   - 含义: 今天休息一天，明天还要继续来。
   - 效果: 只跳过"本次"循环剩余的代码，直接进入"下一次"循环。


"""
# 案例1：计划跑 10 圈
# 1. 测试 break
for i in range(1, 11):
    if i == 5:
        print("太累了，不跑了 (break)")
        break  # 结果: 跑到第4圈就彻底结束，第5圈及后面都不跑了
    print(f"跑第 {i} 圈跑不动了，不跑了")

# 2. 测试 continue
for i in range(1, 11):
    if i == 5:
        print("第5圈鞋带散了，跳过这圈不记成绩 (continue)")
        continue # 结果: 只有第5圈没打卡，第6,7...10圈继续跑
    print(f"正在跑第 {i} 圈")

# 案例2：观察如下的代码,再其中填充指定内容,使其能够完成打印2次,7次,13次'HelloWorld+数字i'
for i in range(1, 11):
    if i % 3 == 0:
        # 在这里填充代码：
        # print(f"Hello World{i}")
        # continue
        print(f"Hello World{i}")
    print(f"Hello World{i}")