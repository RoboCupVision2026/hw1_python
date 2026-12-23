"""第7天 第5题：文件批量创建。

新建 test 目录，创建 i 个文件，每个文件写入 j 行随机字符；
然后遍历目录，在每个文件名和每一行后面追加 -python。
"""

import random
import shutil
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "test"
ASCII_PRINTABLE = "".join(chr(code) for code in range(32, 127))


def read_positive_int(prompt):
    while True:
        text = input(prompt).strip()
        if text.isascii() and text.isdigit() and int(text) > 0:
            return int(text)
        print("输入无效，请输入一个正整数。")


def main():
    file_count = read_positive_int("请输入要创建的文件数量 i：")
    line_count = read_positive_int("请输入每个文件的行数 j：")

    # 每次运行都重新创建 test 目录，避免上次运行的文件干扰本次结果。
    if TEST_DIR.exists():
        shutil.rmtree(TEST_DIR)
    TEST_DIR.mkdir()

    for index in range(1, file_count + 1):
        path = TEST_DIR / f"file_{index}.txt"
        with open(path, "w", encoding="ascii", newline="\n") as file:
            for _ in range(line_count):
                length = random.randint(15, 30)
                line = "".join(random.choices(ASCII_PRINTABLE, k=length))
                file.write(line + "\n")

    files = sorted(path for path in TEST_DIR.iterdir() if path.is_file())

    for path in files:
        with open(path, "r", encoding="ascii") as file:
            lines = file.read().splitlines()

        with open(path, "w", encoding="ascii", newline="\n") as file:
            for line in lines:
                file.write(line + "-python\n")

        # 按题目要求，把 -python 追加到完整文件名后面。
        path.rename(path.with_name(path.name + "-python"))

    renamed_files = sorted(
        path for path in TEST_DIR.iterdir() if path.is_file()
    )
    examples = ", ".join(path.name for path in renamed_files[:3])

    print(f"已创建 {file_count} 个文件，每个文件 {line_count} 行。")
    print(f"已在每一行和每个文件名后面追加 -python，共处理 "
          f"{len(renamed_files)} 个文件。")
    print(f"处理后的文件名示例：{examples}")


if __name__ == "__main__":
    main()
