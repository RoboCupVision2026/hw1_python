"""
第 17 题：文件复制

题面来源：python/8a8791d0e531079002b5fa2d617f4bab_720.png（第 7 天 · 第二题）
----------------------------------------------------------------------
题目：
    在工作目录下写程序创建一个文件（test.txt），并随机生成 i（由用户指定）行内容
    （包含 ASCII 标准的任意非控制字符）。
    写程序实现该文件的拷贝，拷贝文件命名为 copy_test.txt。
    程序分析：随机使用 random 模块；ASCII 标准字符是什么需要利用搜索引擎；
    参考 Python 语言及其运用。

要求：
    - 用 `random.choice` 从可打印 ASCII（如 `string.printable` 去掉控制字符）生成；
    - 拷贝用 `shutil.copyfile` 或自己逐行读写（建议自己写一遍）；
    - 对比两个文件内容一致。
"""


import random
import string
from pathlib import Path


def solve():
    n = int(input())
    d = Path(__file__).parent
    src = d / "test.txt"
    dst = d / "copy_test.txt"
    chars = [c for c in string.printable if c.isprintable()]
    lines = ["".join(random.choice(chars) for _ in range(random.randint(10, 30))) for _ in range(n)]
    with open(src, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    with open(src, encoding="utf-8") as f, open(dst, "w", encoding="utf-8") as g:
        for line in f:
            g.write(line)
    print(len(lines))
    print(src.read_text(encoding="utf-8") == dst.read_text(encoding="utf-8"))


if __name__ == "__main__":
    solve()
