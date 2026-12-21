"""
第 15 题：文件改名

题面来源：python/b570d7bacf14d0400caaecb193da7daa.png（第五题）
----------------------------------------------------------------------
题目：
    在上一题（img 目录 100 个文件）的基础上，随机将其中 50 个文件改名为 .jpg 结尾。
    程序分析：善用搜索引擎。

要求：
    - 用 `os.rename` / `pathlib.Path.rename`；
    - 随机抽 50 个（`random.sample`），注意不要重复改名；
    - 改名前后各打印/统计一次扩展名数量。
"""


import random
from pathlib import Path


def solve():
    d = Path(__file__).parent / "img"
    files = [p for p in d.iterdir() if p.is_file()]
    pngs = [p for p in files if p.suffix == ".png"]
    print(len(files), len(pngs), len(files) - len(pngs))
    for p in random.sample(pngs, min(50, len(pngs))):
        p.rename(p.with_suffix(".jpg"))
    files = [p for p in d.iterdir() if p.is_file()]
    pngs = [p for p in files if p.suffix == ".png"]
    print(len(files), len(pngs), len(files) - len(pngs))


if __name__ == "__main__":
    solve()
