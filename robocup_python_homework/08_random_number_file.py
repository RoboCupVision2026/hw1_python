"""随机数文件（原题第3题）。

创建 data.txt，共 100000 行，每行存放一个 1~100 之间的随机整数。
"""

import random
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data.txt"
LINE_COUNT = 100_000


def main():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for _ in range(LINE_COUNT):
            file.write(f"{random.randint(1, 100)}\n")

    print(f"已创建 {DATA_FILE.name}，共 {LINE_COUNT} 行，"
          "每行是一个 1~100 之间的随机整数。")


if __name__ == "__main__":
    main()
