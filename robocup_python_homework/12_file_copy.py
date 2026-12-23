"""第7天 第2题：文件复制。

根据用户指定的行数 i，创建 test.txt，每行由随机的 ASCII 非控制字符组成，
然后实现该文件的拷贝，保存为 copy_test.txt。
"""

import random
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
TEST_FILE = BASE_DIR / "test.txt"
COPY_FILE = BASE_DIR / "copy_test.txt"
ASCII_PRINTABLE = "".join(chr(code) for code in range(32, 127))


def read_line_count():
    while True:
        text = input("请输入要生成的行数 i：").strip()
        if text.isascii() and text.isdigit() and int(text) > 0:
            return int(text)
        print("输入无效，请输入一个正整数。")


def main():
    line_count = read_line_count()

    with open(TEST_FILE, "w", encoding="ascii", newline="\n") as file:
        for _ in range(line_count):
            length = random.randint(20, 40)
            line = "".join(random.choices(ASCII_PRINTABLE, k=length))
            file.write(line + "\n")

    # 用文件读写实现拷贝，而不是调用 shutil.copyfile。
    with open(TEST_FILE, "r", encoding="ascii") as source:
        content = source.read()

    with open(COPY_FILE, "w", encoding="ascii", newline="\n") as target:
        target.write(content)

    print(f"已创建 test.txt，共 {line_count} 行，内容为随机 ASCII 非控制字符。")
    print("已将 test.txt 复制为 copy_test.txt。")


if __name__ == "__main__":
    main()
