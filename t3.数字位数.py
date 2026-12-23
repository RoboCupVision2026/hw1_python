# 姓名：朱大为
digits = input("请输入一个正整数:").strip()
digits = digits.lstrip("0")
if not digits.isdecimal():
    print("请输入正整数。")
else:
    print(f"这个数位数为{len(digits)}")

    for digit in digits[::-1]:
        print(digit, end='')
    print()
