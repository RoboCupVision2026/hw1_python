"""
第 13 题：随机数文件

题面来源：python/b570d7bacf14d0400caaecb193da7daa.png（第三题（该天第一、二题截图被截断））
----------------------------------------------------------------------
题目：
    创建文件 data.txt，文件共 100000 行，每行存放一个随机的 1~100 之间的整数。
    程序分析：random 库。

要求：
    - 用 `random.randint(1, 100)`；
    - 写文件注意编码和换行；
    - 顺便统计每个数出现次数（可选加分）。
"""


import random
from pathlib import Path


def solve():
    p = Path(__file__).parent / "data.txt"
    nums = [random.randint(1, 100) for _ in range(100000)]
    p.write_text("\n".join(map(str, nums)) + "\n", encoding="utf-8")
    cnt = [0] * 101
    for n in nums:
        cnt[n] += 1
    print(len(nums))
    print(cnt[1:])


if __name__ == "__main__":
    solve()
