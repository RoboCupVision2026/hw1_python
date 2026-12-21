"""
第 20 题：文件批量创建

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（第 7 天 · 第五题）
----------------------------------------------------------------------
题目：
    在当前目录下新建 test 目录，在 test 目录中自建 i（由用户指定）个以上文件，
    向文件中随机输入 j（由用户指定）行随机字符。
    然后遍历该目录下的所有文件，并在所有文件名称和每一个文件的所有行后面增加 -python。
    程序分析：略。

要求：
    - 用 `os.listdir` / `pathlib` 遍历目录；
    - 文件名追加 `-python`（注意扩展名位置），文件每一行末尾也追加；
    - 打印处理前后的文件名清单。
"""


import random
import string
from pathlib import Path


def solve():
    n = int(input())
    m = int(input())
    d = Path(__file__).parent / "test"
    d.mkdir(exist_ok=True)
    chars = string.ascii_letters + string.digits
    names = set()
    while len(names) < n:
        name = "".join(random.choices(chars, k=8)) + ".txt"
        if not (d / name).exists():
            names.add(name)
    for name in names:
        lines = ["".join(random.choices(chars, k=20)) for _ in range(m)]
        (d / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    files = [p for p in d.iterdir() if p.is_file()]
    print(sorted(p.name for p in files))
    for p in files:
        if p.stem.endswith("-python"):
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        p.write_text("\n".join(line + "-python" for line in lines) + "\n", encoding="utf-8")
        p.rename(d / f"{p.stem}-python{p.suffix}")
    print(sorted(p.name for p in d.iterdir() if p.is_file()))


if __name__ == "__main__":
    solve()
