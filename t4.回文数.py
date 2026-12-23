# 姓名：朱大为
digits = input("请输入一个正整数:").strip()
digits = digits.lstrip("0")
if not digits.isdecimal():
    print("请输入一个正整数")
else:
    reverse_digits = digits[::-1]
    if digits == reverse_digits:
        print("回文数")
    else:
        print("不为回文数")
