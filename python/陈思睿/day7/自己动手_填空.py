# -*- coding: utf-8 -*-
"""
第 7 天 · 自己动手（填空版）

五关，对应今天的五道题：
    第 1 关  column_stats          统计某一列（题一）
    第 2 关  copy_file             复制文件（题二）
    第 3 关  append_edges          首尾加内容（题三）
    第 4 关  diff_lines            找出不同的行号（题四）
    第 5 关  batch_create_and_tag  批量建文件 + 改名 + 改内容（题五）

运行：python3 自己动手_填空.py
判分全在系统临时目录里进行，不会动你的文件。
"""

import random
import statistics
import string
from itertools import zip_longest
from pathlib import Path


# ============================ 第 1 关 ============================
def column_stats(path, col=1):
    """
    读取 path（逗号分隔的数字表格），返回第 col 列的统计结果。
    col 是下标，0 表示第一列，1 表示第二列（题目要的是第二列）。

    返回一个字典，键必须正好是这四个：
        {"max": 最大值, "min": 最小值, "avg": 平均值, "median": 中位数}

    例：文件内容 "1,30,5\n2,10,9\n"
        column_stats(path, 1) → {"max": 30, "min": 10, "avg": 20.0, "median": 20.0}

    提示：
        import statistics
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    值列表.append(int(line.split(",")[col]))
        "avg": sum(值列表) / len(值列表)
        "median": statistics.median(值列表)
    """
    values = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                values.append(int(line.split(",")[col]))

    return {
        "max": max(values),
        "min": min(values),
        "avg": statistics.mean(values),
        "median": statistics.median(values),
    }


# ============================ 第 2 关 ============================
def copy_file(src_path, dst_path):
    """
    把 src_path 逐行复制到 dst_path，返回复制的行数。

    提示：
        with open(src, encoding="utf-8") as s, open(dst, "w", encoding="utf-8") as d:
            for line in s:
                d.write(line)
        记得最后 return 行数
    """
    source = Path(src_path)
    destination = Path(dst_path)
    if destination.exists() and source.samefile(destination):
        raise ValueError("源文件和目标文件必须不同")

    line_count = 0
    with source.open(encoding="utf-8", newline="") as src, destination.open(
        "w", encoding="utf-8", newline=""
    ) as dst:
        for line in src:
            dst.write(line)
            line_count += 1

    return line_count


# ============================ 第 3 关 ============================
def append_edges(path, text):
    """
    把 text 加到文件的最开头和最末尾，各占一行。

    例：文件内容是 "aaa\\nbbb\\n"，text 是 "python"
        处理完变成 "python\\naaa\\nbbb\\npython\\n"

    提示：
        原文 = Path(path).read_text(encoding="utf-8").rstrip("\\n")
        新内容 = f"{text}\\n{原文}\\n{text}\\n"
        Path(path).write_text(新内容, encoding="utf-8")
    """
    with open(path, "r+", encoding="utf-8", newline="") as file:
        original = file.read()
        if original and not original.endswith(("\n", "\r")):
            original += "\n"
        file.seek(0)
        file.write(f"{text}\n{original}{text}\n")
        file.truncate()


# ============================ 第 4 关 ============================
def diff_lines(path_a, path_b):
    """
    比较两个文件的每一行，返回所有"内容不同"的行号列表（行号从 1 开始）。

    行数不同时，多出来的那些行也算不同。

    例：a 是 "1\\n2\\n3\\n"，b 是 "1\\nX\\n3\\n"  → 返回 [2]

    提示：
        from itertools import zip_longest
        a = Path(path_a).read_text(encoding="utf-8").splitlines()
        b = Path(path_b).read_text(encoding="utf-8").splitlines()
        for 行号, (x, y) in enumerate(zip_longest(a, b, fillvalue=None), start=1):
            if x != y:
                结果.append(行号)
    """
    lines_a = Path(path_a).read_text(encoding="utf-8").splitlines()
    lines_b = Path(path_b).read_text(encoding="utf-8").splitlines()
    differences = []

    for line_number, (left, right) in enumerate(zip_longest(lines_a, lines_b), start=1):
        if left != right:
            differences.append(line_number)

    return differences


# ============================ 第 5 关 ============================
def batch_create_and_tag(dir_path, file_count, lines_per_file):
    """
    在 dir_path 下：
        1. 创建 file_count 个 .txt 文件，每个写 lines_per_file 行随机字符
        2. 每个文件名后面加 "-python"（保留 .txt 扩展名）
        3. 每个文件的每一行后面加 "-python"
    返回创建的文件个数。

    提示：
        import random, string
        字符集 = string.printable[:94]
        dir_path = Path(dir_path); dir_path.mkdir(exist_ok=True)
        建：for k in range(file_count): 写 file{k}.txt
        快照：文件列表 = sorted(dir_path.glob("*.txt"))
        改名：新路径 = 旧路径.with_name(旧路径.stem + "-python" + 旧路径.suffix)
        改内容：各行 = 路径.read_text(...).splitlines()
               路径.write_text("\\n".join(行 + "-python" for 行 in 各行) + "\\n", encoding="utf-8")
    """
    if file_count < 0 or lines_per_file < 0:
        raise ValueError("文件数和行数不能为负数")

    directory = Path(dir_path)
    directory.mkdir(parents=True, exist_ok=True)
    alphabet = string.ascii_letters + string.digits + string.punctuation + " "
    created = []
    index = 0

    while len(created) < file_count:
        original = directory / f"file{index}.txt"
        tagged = directory / f"file{index}-python.txt"
        index += 1
        if original.exists() or tagged.exists():
            continue

        with original.open("w", encoding="utf-8") as file:
            for _ in range(lines_per_file):
                line = "".join(random.choices(alphabet, k=random.randint(5, 20)))
                file.write(line + "\n")
        created.append((original, tagged))

    # 遍历刚创建的文件清单，目录里其他文件不需要改动。
    for original, tagged in created:
        original.rename(tagged)
        lines = tagged.read_text(encoding="utf-8").splitlines()
        tagged.write_text("".join(f"{line}-python\n" for line in lines), encoding="utf-8")

    return len(created)


# ====================== 下面是自动判分，不用改 ======================
import tempfile


def _check(题目, fn):
    try:
        fn()
    except AssertionError as e:
        print(f"❌ {题目}：{e}")
        return False
    except Exception as e:
        print(f"❌ {题目}：{type(e).__name__}: {e}")
        return False
    print(f"✅ {题目}")
    return True


def main():
    print("=" * 56)
    通过 = 0

    # ---------- 第 1 关 ----------
    def 第1关():
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "t.txt"
            p.write_text("10,30,50\n20,10,90\n5,25,35\n", encoding="utf-8")
            结果 = column_stats(p, 1)
            assert isinstance(结果, dict), "要返回字典"
            for 键 in ("max", "min", "avg", "median"):
                assert 键 in 结果, f"字典里少了键 {键}"
            assert 结果["max"] == 30, f"最大值应为 30，得到 {结果['max']}"
            assert 结果["min"] == 10, f"最小值应为 10，得到 {结果['min']}"
            assert abs(float(结果["avg"]) - 65 / 3) < 0.05, f"平均值应为 21.67 左右，得到 {结果['avg']}"
            assert abs(float(结果["median"]) - 25) < 0.001, f"中位数应为 25，得到 {结果['median']}"

    # ---------- 第 2 关 ----------
    def 第2关():
        with tempfile.TemporaryDirectory() as td:
            src = Path(td) / "a.txt"
            dst = Path(td) / "b.txt"
            src.write_text("第一行\n第二行\n第三行\n", encoding="utf-8")
            行数 = copy_file(src, dst)
            assert dst.exists(), "目标文件没生成"
            assert dst.read_text(encoding="utf-8") == src.read_text(encoding="utf-8"), "复制出来的内容不一致"
            assert 行数 == 3, f"应该返回 3 行，得到 {行数}"

    # ---------- 第 3 关 ----------
    def 第3关():
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "a.txt"
            p.write_text("aaa\nbbb\n", encoding="utf-8")
            append_edges(p, "python")
            行 = p.read_text(encoding="utf-8").splitlines()
            assert 行[0] == "python", f"第一行应该是 python，得到 {行[0]!r}"
            assert 行[-1] == "python", f"最后一行应该是 python，得到 {行[-1]!r}"
            assert 行[1:3] == ["aaa", "bbb"], f"中间内容被改坏了：{行[1:3]}"

    # ---------- 第 4 关 ----------
    def 第4关():
        with tempfile.TemporaryDirectory() as td:
            a = Path(td) / "a.txt"
            b = Path(td) / "b.txt"
            a.write_text("1\n2\n3\n", encoding="utf-8")
            b.write_text("1\nX\n3\n4\n", encoding="utf-8")
            结果 = diff_lines(a, b)
            assert 结果 == [2, 4], f"应该返回 [2, 4]（第2行不同、第4行多出来），得到 {结果}"

    # ---------- 第 5 关 ----------
    def 第5关():
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / "test"
            个数 = batch_create_and_tag(d, 3, 2)
            assert 个数 == 3, f"应该返回 3，得到 {个数}"
            文件 = sorted(d.glob("*.txt"))
            assert len(文件) == 3, f"应该生成 3 个 .txt，实际 {len(文件)} 个"
            for p in 文件:
                assert p.stem.endswith("-python"), f"{p.name} 名字后面没加 -python"
                行 = p.read_text(encoding="utf-8").splitlines()
                assert len(行) == 2, f"{p.name} 应该有 2 行，实际 {len(行)} 行"
                assert all(x.endswith("-python") for x in 行), f"{p.name} 有行没加 -python"

    if _check("第 1 关 column_stats", 第1关):
        通过 += 1
    if _check("第 2 关 copy_file", 第2关):
        通过 += 1
    if _check("第 3 关 append_edges", 第3关):
        通过 += 1
    if _check("第 4 关 diff_lines", 第4关):
        通过 += 1
    if _check("第 5 关 batch_create_and_tag", 第5关):
        通过 += 1

    print("-" * 56)
    if 通过 == 5:
        print("🎉 五关全过！第 7 天完成，整套练习结束。")
        print("   回到 讲义_第7天.md 第九节，把 6 道自测过一遍。")
    else:
        print(f"完成 {通过}/5。")
        print("   第 1 关 → split(',') 取 col、记得 int()")
        print("   第 2 关 → with 里同时开两个文件，remember return")
        print("   第 3 关 → read_text → 拼 → write_text")
        print("   第 4 关 → zip_longest 比长度，enumerate 给行号")
        print("   第 5 关 → 先 glob 快照，再改名，再改内容")


if __name__ == "__main__":
    main()
