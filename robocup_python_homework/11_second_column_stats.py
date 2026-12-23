"""第7天 第1题：文件输入。

生成一个 10 行 3 列的随机数文件，以逗号分隔，
读取文件并输出第二列的最大值、最小值、平均值和中位数。
"""

import random
import statistics
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "random_10x3.txt"
ROW_COUNT = 10
COLUMN_COUNT = 3


def main():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        for _ in range(ROW_COUNT):
            row = [
                random.randint(1, 100)
                for _ in range(COLUMN_COUNT)
            ]
            file.write(",".join(map(str, row)) + "\n")

    second_column = []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            columns = line.split(",")
            if len(columns) != COLUMN_COUNT:
                raise ValueError("文件某一行的列数不是 3。")
            second_column.append(int(columns[1]))

    print(f"已生成 {DATA_FILE.name}（10 行 3 列随机数）。")
    print("第二列数据：", second_column)
    print("最大值：", max(second_column))
    print("最小值：", min(second_column))
    print(f"平均值：{statistics.mean(second_column):.2f}")
    print(f"中位数：{statistics.median(second_column):g}")


if __name__ == "__main__":
    main()
