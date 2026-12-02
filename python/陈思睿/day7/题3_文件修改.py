# -*- coding: utf-8 -*-
"""
第 7 天 · 题三：文件修改

题目：
    读取上述 test.txt 的文件内容，分别在文件的开头和结尾处追加字符串 python。
程序分析：
    查询 Python 文件对象支持的方法，例如有 seek、tell 等等。

────────────────────────────────────────────
先想清楚一个事实：
    文件不支持"在中间插入"。你能做的只有：读出来 → 在内存里拼好 → 写回去。
    或者用 r+ 模式 + seek 定位 + truncate 截断，本质上也是"覆盖重写"。

新语法，先认一遍：
    "r+"                读写模式，不清空原内容
    f.read()            读全部
    f.tell()            当前读到哪了（字节位置）
    f.seek(0)           把读取位置挪到开头
    f.write(...)        从当前位置开始覆盖写入
    f.truncate()        把当前位置之后的旧内容全部截掉
    path.read_text()    一步读整个文件（pathlib 的便捷方法）
"""

from pathlib import Path

BASE = Path(__file__).parent
TEST = BASE / "test.txt"
PY = "python"

if not TEST.exists():
    print(f"找不到 {TEST.name}，请先运行 题2_文件复制.py")
    raise SystemExit(0)

# 重跑保护：如果第一行已经是 python，就不重复加
if TEST.read_text(encoding="utf-8").startswith(PY + "\n"):
    print("看起来已经改过了，跳过（避免重复追加）")
    raise SystemExit(0)


# ==========================================================
# 方法一：用 r+ 模式 + seek / tell / truncate（题目提示的方法）
# ==========================================================
print("=" * 50)
print("方法一：r+ + seek + truncate")
print("=" * 50)

with open(TEST, "r+", encoding="utf-8") as f:
    原文 = f.read()                        # 一口气读完，游标跑到文件末尾
    print("读完之后，游标在：", f.tell(), "（文件末尾）")

    f.seek(0)                              # 把游标挪回开头，准备覆盖写
    print("seek(0) 之后，游标在：", f.tell())

    新内容 = f"{PY}\n{原文.rstrip(chr(10))}\n{PY}\n"
    f.write(新内容)                        # 从开头覆盖写入

    # 如果新内容比原文短，文件末尾会残留旧数据，
    # truncate() 把"当前位置之后"的全部砍掉，保证文件干净
    f.truncate()

print("改完的文件内容：")
print(TEST.read_text(encoding="utf-8"))


# ==========================================================
# 方法二：读 -> 拼接 -> 重写（最直观，日常推荐）
# ==========================================================
# 上面方法一已经改过了，这里只演示写法，不再执行：
#
# 原文 = TEST.read_text(encoding="utf-8").rstrip("\n")
# 新内容 = f"{PY}\n{原文}\n{PY}\n"
# TEST.write_text(新内容, encoding="utf-8")
#
# 区别：
#   方法一在原地改，省内存，但要小心 truncate
#   方法二更好懂，文件不大时优先用它
