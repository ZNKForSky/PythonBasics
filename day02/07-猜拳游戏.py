# 案例: 猜拳游戏
# 需求: 玩家输入手势 vs 电脑随机手势，进行比较并判定胜负。

# --- 知识点铺垫: 随机数的生成 ---

# 1. 导入模块
import random

# 2. 获取指定范围内的随机整数
# 语法: random.randint(a, b)
# 特点: 生成 [a, b] 范围内的整数，包含 a 和 b (闭区间)。
print(f"随机数示例: {random.randint(1, 3)}")
print('-' * 28)

# --- 游戏逻辑实现 ---
# 规则映射: 石头 -> 1, 剪刀 -> 2, 布 -> 3

player_input = input("请输入您的选择（1-石头, 2-剪刀, 3-布）：")

# 1. 简化的输入校验
if player_input not in ["1", "2", "3"]:
    print("输入不合法，请输入 1、2 或 3")
else:
    player_choice = int(player_input)
    computer_choice = random.randint(1, 3)

    print(f"电脑选择了: {computer_choice}")

    # 2. 简化的胜负判定
    # 只需要定义“玩家赢”的所有情况，其他就是平局或输
    # 赢的情况: (石头1 vs 剪刀2), (剪刀2 vs 布3), (布3 vs 石头1)
    win_cases = [(1, 2), (2, 3), (3, 1)]

    if player_choice == computer_choice:
        print("平局！")
    elif (player_choice, computer_choice) in win_cases:
        print("您赢了！")
    else:
        print("您输了！")
