"""
阿里百炼API测试 - 年份问题修复示例
问题：应用回答当前年份不正确
解决方案：在提示词中明确当前日期，或使用系统消息传递当前时间
"""

from datetime import datetime

import dashscope
from dashscope import Generation

# 配置API Key（请替换为您的实际API Key）
# dashscope.api_key = 'YOUR_API_KEY_HERE'


def get_current_year_info():
    """获取当前年份和生肖信息"""
    now = datetime.now()
    current_year = now.year

    # 天干地支和生肖对应表（简化版，从2024年开始）
    # 2024年是甲辰年（龙年）
    gan_zhi_animals = {
        2024: ("甲辰", "龙"),
        2025: ("乙巳", "蛇"),
        2026: ("丙午", "马"),
        2027: ("丁未", "羊"),
        2028: ("戊申", "猴"),
    }

    gan_zhi, animal = gan_zhi_animals.get(current_year, ("未知", "未知"))
    return current_year, gan_zhi, animal


def test_year_question_with_context():
    """测试带上下文信息的年份问题"""
    current_year, gan_zhi, animal = get_current_year_info()

    # 方法1：在用户消息中包含当前日期信息
    messages = [
        {
            "role": "system",
            "content": f"当前日期是{datetime.now().strftime('%Y年%m月%d日')}，当前年份是{current_year}年（{gan_zhi}年，{animal}年）。请准确回答关于年份的问题。",
        },
        {"role": "user", "content": "现在是哪一年？明年是哪一年？"},
    ]

    try:
        response = Generation.call(
            model="qwen-turbo",  # 或使用您创建应用时指定的模型
            messages=messages,
            result_format="message",
        )

        if response.status_code == 200:
            print("=" * 50)
            print("实际当前年份信息：")
            print(f"  年份：{current_year}年")
            print(f"  天干地支：{gan_zhi}年")
            print(f"  生肖：{animal}年")
            print("=" * 50)
            print("\n模型回答：")
            print(response.output.choices[0].message.content)
            print("=" * 50)
        else:
            print(f"API调用失败: {response.status_code}")
            print(response.message)
    except Exception as e:
        print(f"发生错误: {e}")


def test_year_question_simple():
    """简单测试年份问题（可能出错的方式）"""
    messages = [{"role": "user", "content": "现在是哪一年？明年是哪一年？"}]

    try:
        response = Generation.call(
            model="qwen-turbo", messages=messages, result_format="message"
        )

        if response.status_code == 200:
            print("\n【简单提问方式 - 可能出错】")
            print("模型回答：")
            print(response.output.choices[0].message.content)
        else:
            print(f"API调用失败: {response.status_code}")
    except Exception as e:
        print(f"发生错误: {e}")


def create_prompt_template():
    """创建提示词模板，用于在阿里百炼平台配置"""
    current_year, gan_zhi, animal = get_current_year_info()

    template = f"""
你是一个准确的时间助手。请记住以下重要信息：

当前日期：{datetime.now().strftime('%Y年%m月%d日')}
当前年份：{current_year}年（{gan_zhi}年，{animal}年）

重要规则：
1. 当用户问"现在"或"今年"时，指的是{current_year}年
2. 当用户问"明年"时，指的是{current_year + 1}年（{gan_zhi}年的下一年）
3. 请始终基于当前实际日期回答，不要使用训练数据中的旧日期

请准确回答用户关于年份和时间的问题。
"""

    print("=" * 50)
    print("推荐的系统提示词（可复制到阿里百炼应用配置中）：")
    print("=" * 50)
    print(template)
    print("=" * 50)

    return template


if __name__ == "__main__":
    print("阿里百炼年份问题修复示例\n")

    # 显示当前年份信息
    current_year, gan_zhi, animal = get_current_year_info()
    print(f"系统检测到的当前年份：{current_year}年（{gan_zhi}年，{animal}年）\n")

    # 生成推荐的系统提示词
    create_prompt_template()

    print("\n注意：")
    print("1. 如果使用API调用，请取消注释上面的API Key配置")
    print(
        "2. 如果是在阿里百炼平台创建的应用，请将上面的提示词模板复制到应用的'系统提示词'配置中"
    )
    print("3. 建议在系统提示词中明确当前日期，避免模型使用过时的训练数据")

    # 如果需要测试API，取消下面的注释
    # test_year_question_with_context()
    # test_year_question_simple()
