"""
第 19 题：文件对比

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（第 7 天 · 第四题）
----------------------------------------------------------------------
题目：
    读取 test.txt 和 copy_test.txt 的内容，检查他们的每一行内容是否相同，
    输出所有不同的行的编号。
    程序分析：同第三题。

要求：
    - 逐行读取两个文件（`zip` 或索引）；
    - 输出不同行的行号（从 1 开始）；
    - 注意两个文件行数不同的情况也要处理。
"""


from itertools import zip_longest
from pathlib import Path


def solve():
    d = Path(__file__).parent
    a = (d / "test.txt").read_text(encoding="utf-8").splitlines()
    b = (d / "copy_test.txt").read_text(encoding="utf-8").splitlines()
    diff = [i + 1 for i, (x, y) in enumerate(zip_longest(a, b)) if x != y]
    print(diff)


if __name__ == "__main__":
    solve()
