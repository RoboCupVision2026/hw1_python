# -*- coding: utf-8 -*-
"""
第 7 天 · 题四：文件对比

题目：
    读取 test.txt 和 copy_test.txt 的内容，检查它们的每一行内容是否相同，
    输出所有不同的行的编号。

────────────────────────────────────────────
新语法，先认一遍：
    text.splitlines()            把整段文本按行切成列表（不带 \n）
    zip(a, b)                    把两个列表"拉链式"配对：第1个配第1个……
    zip_longest(a, b)            同上，但短的自动用 None 补齐（行数不同也能比）
    enumerate(配对结果, start=1) 同时拿到"第几行"和"这一对内容"
"""

from itertools import zip_longest
from pathlib import Path

BASE = Path(__file__).parent
A = BASE / "test.txt"
B = BASE / "copy_test.txt"

if not (A.exists() and B.exists()):
    print("缺少 test.txt 或 copy_test.txt，请先运行 题2_文件复制.py")
    raise SystemExit(0)


# ==========================================================
# 第一步：读成行列表
# ==========================================================
# splitlines() 比 read_text().split("\n") 更稳：
# 它认识 \n、\r\n 等不同换行符，也不会在末尾多出一个空字符串
a_行 = A.read_text(encoding="utf-8").splitlines()
b_行 = B.read_text(encoding="utf-8").splitlines()

print(f"{A.name}：{len(a_行)} 行")
print(f"{B.name}：{len(b_行)} 行")


# ==========================================================
# 第二步：逐行配对比较
# ==========================================================
# zip 遇到短的停：如果行数不同，多出来的行就不会比。
# zip_longest 用 fillvalue 补齐，保证"多出来的行"也能被发现。
不同行号 = []

for 行号, (左, 右) in enumerate(zip_longest(a_行, b_行, fillvalue=None), start=1):
    if 左 != 右:
        不同行号.append(行号)


# ==========================================================
# 第三步：输出结果
# ==========================================================
if not 不同行号:
    print("✅ 两个文件逐行完全相同")
else:
    print(f"共有 {len(不同行号)} 行不同，行号：{不同行号}")
    for 行号 in 不同行号[:5]:                     # 只展示前几个举例
        左 = a_行[行号 - 1] if 行号 <= len(a_行) else "（没有这一行）"
        右 = b_行[行号 - 1] if 行号 <= len(b_行) else "（没有这一行）"
        print(f"  第 {行号} 行：")
        print(f"    test.txt      : {左!r}")
        print(f"    copy_test.txt : {右!r}")


# ==========================================================
# 附：标准库 difflib 一行出差异（了解）
# ==========================================================
# import difflib
# for line in difflib.unified_diff(a_行, b_行, "test.txt", "copy_test.txt", lineterm=""):
#     print(line)
