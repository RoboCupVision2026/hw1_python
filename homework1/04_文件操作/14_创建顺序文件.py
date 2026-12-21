"""
第 14 题：创建顺序文件

题面来源：python/b570d7bacf14d0400caaecb193da7daa.png（第四题）
----------------------------------------------------------------------
题目：
    在当前 .py 文件所在目录新建目录 img，里面包含 100 个文件，
    100 个文件名各不相同（例如 X4G5.png 这种随机名）。
    程序分析：Python 的 pathlib 库和 os 库都提供了文件路径相关的函数和类。

要求：
    - 用 `os.makedirs` / `pathlib.Path.mkdir(exist_ok=True)`；
    - 随机文件名保证不重复（可用 set 去重或 uuid）；
    - 不要覆盖已有文件。
"""


import random
from pathlib import Path


def solve():
    d = Path(__file__).parent / "img"
    d.mkdir(exist_ok=True)
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    files = [p for p in d.iterdir() if p.is_file()]
    while len(files) < 100:
        name = "".join(random.choices(chars, k=4)) + ".png"
        p = d / name
        if not p.exists():
            p.touch()
            files.append(p)
    print(len(files))


if __name__ == "__main__":
    solve()
