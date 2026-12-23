"""第1天 第3题：斐波那契数列。

输出斐波那契数列的前 20 项，数列从 0、1 开始。
"""


def main():
    first, second = 0, 1
    sequence = []

    for _ in range(20):
        sequence.append(first)
        first, second = second, first + second

    print("斐波那契数列前20项：")
    print(" ".join(map(str, sequence)))


if __name__ == "__main__":
    main()
