"""第7天 第4题：文件对比。

逐行读取 test.txt 和 copy_test.txt，输出所有内容不同的行的编号。
"""

from itertools import zip_longest
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEST_FILE = BASE_DIR / "test.txt"
COPY_FILE = BASE_DIR / "copy_test.txt"


def main():
    if not TEST_FILE.exists() or not COPY_FILE.exists():
        print("文件不完整，请先运行 12_file_copy.py。")
        return

    with open(TEST_FILE, "r", encoding="ascii") as file:
        test_lines = file.read().splitlines()

    with open(COPY_FILE, "r", encoding="ascii") as file:
        copy_lines = file.read().splitlines()

    different_lines = []
    for line_number, (left, right) in enumerate(
        zip_longest(test_lines, copy_lines), start=1
    ):
        if left != right:
            different_lines.append(line_number)

    if different_lines:
        print("内容不同的行号：", " ".join(map(str, different_lines)))
    else:
        print("两个文件的所有行内容完全相同。")


if __name__ == "__main__":
    main()
