# -*- coding: utf-8 -*-
"""
第 7 天 · 题二：文件复制

题目：
    在工作目录下写程序创建一个文件（test.txt），并随机生成 i（由用户指定）行内容
    （包含 ASCII 标准的任意非控制字符）。
    写程序实现该文件的拷贝，拷贝文件命名为 copy_test.txt。
程序分析：随机使用 random 模块；ASCII 标准字符是什么需要查一下。

────────────────────────────────────────────
新语法，先认一遍：
    string.printable          所有可打印 ASCII 字符（95 个，含空格和 \t 等）
    string.printable[:94]     前 94 个 = 数字 + 大写 + 小写 + 标点，没有空白
    random.choices(字符集, k=n) 随机抽 n 个字符
    input("提示")              读用户输入（字符串）
    int(...)                  转整数
    try / except              兜底：用户直接回车或没输入时不崩
    with open(a) as x, open(b) as y:   一次开两个文件
"""

import random
import string
from pathlib import Path

BASE = Path(__file__).parent
TEST = BASE / "test.txt"
COPY = BASE / "copy_test.txt"

# ==========================================================
# 第一步：问用户要几行
# ==========================================================
try:
    i = int(input("请输入要生成的行数 i："))
except (EOFError, ValueError):
    # EOFError：没有输入（比如重定向运行）；ValueError：输入的不是数字
    i = 5
    print(f"（没有读到有效输入，默认按 {i} 行处理）")

# ASCII 可打印字符：编号 32~126。
# string.printable 里除了它们还有空格、\t、\n 等空白字符，
# 前 94 个正好是"数字 + 字母 + 标点"，满足"非控制字符"的要求
字符集 = string.printable[:94]
print(f"可用的字符有 {len(字符集)} 个，例如：{字符集[:20]}...")


# ==========================================================
# 第二步：生成 test.txt
# ==========================================================
with open(TEST, "w", encoding="utf-8") as f:
    for _ in range(i):
        长度 = random.randint(10, 30)                     # 每行长度在 10~30 之间
        行 = "".join(random.choices(字符集, k=长度))
        f.write(行 + "\n")

print(f"已生成 {TEST.name}，共 {i} 行")


# ==========================================================
# 第三步：复制（读一行，写一行）
# ==========================================================
# 一个 with 里可以同时打开两个文件，用逗号隔开：
#   src 负责读，dst 负责写
with open(TEST, encoding="utf-8") as src, open(COPY, "w", encoding="utf-8") as dst:
    for 行 in src:
        dst.write(行)

print(f"已复制到 {COPY.name}")

# 另一种更快的写法（一次性按字节拷贝，适合大文件）：
#     import shutil
#     shutil.copyfile(TEST, COPY)
# 题目要练习"读和写"，所以上面用逐行拷贝。


# ==========================================================
# 第四步：验证两个文件一模一样
# ==========================================================
原文 = TEST.read_text(encoding="utf-8")
副本 = COPY.read_text(encoding="utf-8")

assert 原文 == 副本, "复制结果和原文不一致！"
print("✅ 校验通过：两个文件内容完全相同")
print(f"   原文 {len(原文)} 字符，副本 {len(副本)} 字符")
