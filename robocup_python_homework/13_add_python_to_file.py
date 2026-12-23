"""第7天 第3题：文件修改。

读取 test.txt，分别在文件的开头和结尾处追加字符串 python。
"""

import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEST_FILE = BASE_DIR / "test.txt"


def main():
    if not TEST_FILE.exists():
        print("未找到 test.txt，请先运行 12_file_copy.py。")
        return

    with open(TEST_FILE, "r+", encoding="ascii") as file:
        original = file.read()

        # 先在开头写入 python，再把原内容完整写回。
        file.seek(0, os.SEEK_SET)
        file.write("python" + original)

        # 定位到文件末尾，追加第二个 python。
        file.seek(0, os.SEEK_END)
        file.write("python")

    print("已在 test.txt 的开头和结尾各追加字符串 python。")


if __name__ == "__main__":
    main()
