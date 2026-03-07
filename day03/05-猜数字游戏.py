"""
🔥 挑战: 猜数字大作战

1. 游戏开局:
   电脑在后台悄悄生成一个 1~100 之间的神秘数字。

2. 玩家挑战:
   你需要在控制台输入数字来猜它是多少。

3. 裁判反馈 (循环进行):
   - 猜大了? 电脑提示: "太大了，往小了猜!" -> 继续猜
   - 猜小了? 电脑提示: "太小了，往大了猜!" -> 继续猜
   - 猜对了? 电脑提示: "恭喜你，猜对了!" -> 游戏结束 (退出程序)
"""
import random
secret_number = random.randint(1, 100)
while True:
    guess_number = int(input("请输入一个1-100之间的数字: "))
    if guess_number > secret_number:
        print("太大了，往小了猜!")
    elif guess_number < secret_number:
        print("太小了，往大了猜!")
    else:
        print("恭喜你，猜对了!")
        break