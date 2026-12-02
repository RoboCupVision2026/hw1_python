# -*- coding: utf-8 -*-
"""
第 7 天 · 题五：文件批量创建

题目：
    在当前目录下新建 test 目录，在 test 目录中自建 i（由用户指定）个以上文件，
    向文件中随机输入 j（由用户指定）行随机字符，
    然后遍历该目录下的所有文件，并在所有文件名称和每一个文件的所有行后面增加 -python。
程序分析：略（就是前面几天的组合：建目录 + 建文件 + 遍历 + 改名 + 改内容）

────────────────────────────────────────────
这道题是"综合题"，把这一天前面四题的动作拼在一起：
    建目录/建文件   → 题二
    遍历目录        → 题五
    改名            → 第 5 天的题三
    改内容          → 题三

⚠️ 大坑：一边遍历目录一边改名，会踩第 3 天那个"边遍历边改"的坑。
   正确做法：先把文件列表"快照"下来，再照快照操作。
"""

import random
import string
from pathlib import Path

BASE = Path(__file__).parent
TEST_DIR = BASE / "test"
字符集 = string.printable[:94]


# ==========================================================
# 第一步：问用户要 i 和 j
# ==========================================================
def 要一个整数(提示, 默认值):
    """读一个整数；没读到或输入不对，就用默认值，别让程序崩。"""
    try:
        return int(input(提示))
    except (EOFError, ValueError):
        print(f"（没有有效输入，默认 {默认值}）")
        return 默认值


i = 要一个整数("要创建几个文件？i = ", 5)
j = 要一个整数("每个文件写几行？j = ", 3)


# ==========================================================
# 第二步：建目录 + 建文件
# ==========================================================
TEST_DIR.mkdir(exist_ok=True)

for 序号 in range(i):
    路径 = TEST_DIR / f"file{序号}.txt"
    with open(路径, "w", encoding="utf-8") as f:
        for _ in range(j):
            长度 = random.randint(5, 20)
            f.write("".join(random.choices(字符集, k=长度)) + "\n")

print(f"已在 {TEST_DIR.name}/ 下创建 {i} 个文件，每个 {j} 行")


# ==========================================================
# 第三步：快照文件列表
# ==========================================================
# 关键：list(...) 先把目录内容"拍张照"存进列表，
# 之后就算目录在变，我们遍历的也是这张照片，不会漏也不会越界
文件列表 = sorted(TEST_DIR.glob("*.txt"))
print(f"当前有 {len(文件列表)} 个 .txt 文件")


# ==========================================================
# 第四步：给文件名加 -python
# ==========================================================
改名后的列表 = []

for 旧路径 in 文件列表:
    if 旧路径.stem.endswith("-python"):     # 已经加过就跳过（重跑安全）
        改名后的列表.append(旧路径)
        continue

    新路径 = 旧路径.with_name(旧路径.stem + "-python" + 旧路径.suffix)
    旧路径.rename(新路径)
    改名后的列表.append(新路径)

print("改名完成，例如：", [p.name for p in 改名后的列表[:3]])


# ==========================================================
# 第五步：给每一行后面加 -python
# ==========================================================
for 路径 in 改名后的列表:
    各行 = 路径.read_text(encoding="utf-8").splitlines()
    新各行 = [行 + "-python" for 行 in 各行]
    路径.write_text("\n".join(新各行) + "\n", encoding="utf-8")

print("内容修改完成")


# ==========================================================
# 第六步：验收
# ==========================================================
print("\n目录内容：")
for p in sorted(TEST_DIR.iterdir()):
    print(f"  {p.name:<20} {p.stat().st_size:>4} 字节")

示例 = sorted(改名后的列表)[0]
print(f"\n{示例.name} 的内容：")
print(示例.read_text(encoding="utf-8"))

# 校验：名字都带 -python，每行都以 -python 结尾
for p in TEST_DIR.glob("*.txt"):
    assert p.stem.endswith("-python"), f"{p.name} 名字没加 -python"
    for 行 in p.read_text(encoding="utf-8").splitlines():
        assert 行.endswith("-python"), f"{p.name} 里有行没加 -python"

print("✅ 校验通过：文件名和每一行都加上了 -python")
