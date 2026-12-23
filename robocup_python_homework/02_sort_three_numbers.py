"""第1天 第2题：排序。

输入三个整数，将它们按从小到大的顺序输出。
"""


def read_three_integers():
    while True:
        text = input("请输入三个整数（用空格分隔）：").strip()
        parts = text.replace(",", " ").split()

        if len(parts) != 3:
            print("需要输入三个整数，请重新输入。")
            continue

        try:
            return [int(part) for part in parts]
        except ValueError:
            print("输入中含有非整数，请重新输入。")


def main():
    numbers = read_three_integers()
    numbers.sort()
    print("从小到大排序：", " ".join(map(str, numbers)))


if __name__ == "__main__":
    main()
