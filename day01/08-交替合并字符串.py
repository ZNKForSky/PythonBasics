"""
交替合并字符串
给你两个字符串 word1 和 word2。请你从 word1 开始，通过交替添加字母来合并字符串。
如果一个字符串比另一个字符串长，就将多出来的字母追加到合并后字符串的末尾。
"""

from itertools import zip_longest


def merge_alternately(word1: str, word2: str) -> str:
    """
    交替合并两个字符串

    参数:
        word1: 第一个字符串
        word2: 第二个字符串

    返回:
        合并后的字符串
    """
    result = []
    # 找到两个字符串的最小长度
    min_len = min(len(word1), len(word2))

    # 交替添加字符，直到较短字符串的末尾
    for i in range(min_len):
        result.append(word1[i])
        result.append(word2[i])

    # 将较长字符串剩余部分追加到结果末尾
    if len(word1) > len(word2):
        result.append(word1[min_len:])
    elif len(word2) > len(word1):
        result.append(word2[min_len:])

    return "".join(result)


# 方式二：使用zip函数（更Pythonic）
def merge_alternately_v2(word1: str, word2: str) -> str:
    """
    使用zip函数交替合并两个字符串（更简洁的写法）
    """
    result = []
    # zip会以最短的序列长度为准
    for char1, char2 in zip(word1, word2):
        result.append(char1)
        result.append(char2)

    # 追加剩余部分
    result.append(word1[len(word2) :])  # 如果word1更长，追加剩余部分
    result.append(word2[len(word1) :])  # 如果word2更长，追加剩余部分

    return "".join(result)


# 方式三：使用列表推导式（最简洁）
def merge_alternately_v3(word1: str, word2: str) -> str:
    """
    使用列表推导式交替合并（最简洁的写法）
    """
    # 交替添加字符，然后追加剩余部分
    return (
        "".join(char1 + char2 for char1, char2 in zip(word1, word2))
        + word1[len(word2) :]
        + word2[len(word1) :]
    )


# 测试示例
if __name__ == "__main__":
    # 示例 1
    word1 = "abc"
    word2 = "pqr"
    result1 = merge_alternately(word1, word2)
    print(f"示例1：word1='{word1}', word2='{word2}'")
    print(f"输出：'{result1}'")
    print(f"预期：'apbqcr'")
    print(f"结果：{'✓' if result1 == 'apbqcr' else '✗'}\n")

    # 示例 2
    word1 = "ab"
    word2 = "pqrs"
    result2 = merge_alternately(word1, word2)
    print(f"示例2：word1='{word1}', word2='{word2}'")
    print(f"输出：'{result2}'")
    print(f"预期：'apbqrs'")
    print(f"结果：{'✓' if result2 == 'apbqrs' else '✗'}\n")

    # 示例 3
    word1 = "abcd"
    word2 = "pq"
    result3 = merge_alternately(word1, word2)
    print(f"示例3：word1='{word1}', word2='{word2}'")
    print(f"输出：'{result3}'")
    print(f"预期：'apbqcd'")
    print(f"结果：{'✓' if result3 == 'apbqcd' else '✗'}\n")

    # 测试所有三种方法
    print("=" * 50)
    print("测试所有三种实现方式：")
    test_cases = [
        ("abc", "pqr"),
        ("ab", "pqrs"),
        ("abcd", "pq"),
        ("a", "bcd"),
        ("xyz", "a"),
    ]

    for w1, w2 in test_cases:
        r1 = merge_alternately(w1, w2)
        r2 = merge_alternately_v2(w1, w2)
        r3 = merge_alternately_v3(w1, w2)
        print(f"word1='{w1}', word2='{w2}'")
        print(f"  方法1: {r1}")
        print(f"  方法2: {r2}")
        print(f"  方法3: {r3}")
        print(f"  一致性: {'✓' if r1 == r2 == r3 else '✗'}\n")


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ans = []
        for x, y in zip_longest(word1, word2, fillvalue=""):
            if x:
                ans.append(x)
            if y:
                ans.append(y)
        return "".join(ans)
