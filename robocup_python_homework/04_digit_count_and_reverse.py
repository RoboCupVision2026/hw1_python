"""数字位数（原题第3题）。

输入一个任意位数的正整数，求它是几位数，并逆序打印各位数字。
"""


def read_positive_integer():
    while True:
        text = input("请输入一个正整数：").strip()
        # 这里不转换成 int，可以处理任意长度的正整数。
        if text.isascii() and text.isdigit() and text.strip("0"):
            return text.lstrip("0")
        print("输入无效，请输入一个正整数。")


def main():
    number = read_positive_integer()
    print(f"这是一个 {len(number)} 位数。")
    print("逆序打印各位数字：", "".join(reversed(number)))


if __name__ == "__main__":
    main()
