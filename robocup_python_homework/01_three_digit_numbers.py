"""第1天 第1题：组成三位数。

用 1、2、3、4 组成各位互不相同且无重复数字的三位数，
输出个数以及所有满足条件的三位数。
"""


def main():
    digits = [1, 2, 3, 4]
    numbers = []

    for hundreds in digits:
        for tens in digits:
            for ones in digits:
                if hundreds != tens and hundreds != ones and tens != ones:
                    numbers.append(hundreds * 100 + tens * 10 + ones)

    print(f"能组成 {len(numbers)} 个三位数：")
    for number in numbers:
        print(number)


if __name__ == "__main__":
    main()
