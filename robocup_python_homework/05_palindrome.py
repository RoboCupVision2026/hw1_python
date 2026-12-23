"""回文数（原题第4题）。

输入一个任意位数的正整数，判断它是不是回文数。
"""


def read_positive_integer():
    while True:
        text = input("请输入一个正整数：").strip()
        if text.isascii() and text.isdigit() and text.strip("0"):
            return text.lstrip("0")
        print("输入无效，请输入一个正整数。")


def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def main():
    number = read_positive_integer()
    if is_palindrome(number):
        print(f"{number} 是回文数。")
    else:
        print(f"{number} 不是回文数。")


if __name__ == "__main__":
    main()
