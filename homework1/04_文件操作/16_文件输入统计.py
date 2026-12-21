"""
第 16 题：文件输入

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（日期：第 7 天 · 第一题）
----------------------------------------------------------------------
题目：
    自行制作一个 10 行 3 列的文件，每列内容为随机数，以逗号作为分割符。
    写程序输出第二列的最大值、最小值、平均值、中位数。
    程序分析：随机数的生成有 random 标准库。

要求：
    - 先生成文件（10 行 × 3 列，逗号分隔），再读回来；
    - 第二列：max / min / mean / median（`statistics.median`）；
    - 输出保留合适的小数位。
"""


import random
import statistics
from pathlib import Path


def solve():
    p = Path(__file__).parent / "data.txt"
    rows = [[random.randint(1, 100) for _ in range(3)] for _ in range(10)]
    p.write_text("\n".join(",".join(map(str, r)) for r in rows) + "\n", encoding="utf-8")
    a = [int(line.split(",")[1]) for line in p.read_text(encoding="utf-8").splitlines()]
    print("最大值:", max(a))
    print("最小值:", min(a))
    print("平均值:", f"{sum(a) / len(a):.2f}")
    print("中位数:", statistics.median(a))


if __name__ == "__main__":
    solve()
