from pathlib import Path
import random
import statistics
BASE = Path(__file__).resolve().parent
def main():
    file_path = BASE / "numbers.txt"
    with file_path.open("w", encoding="utf-8") as file:
        for _ in range(10):
            row = [random.randint(1, 100) for _ in range(3)]
            file.write(",".join(map(str, row)) + "\n")

    with file_path.open("r", encoding="utf-8") as file:
        second_column = [int(line.split(",")[1]) for line in file if line.strip()]
    print(f"第二列数据：{second_column}")
    print(f"最大值：{max(second_column)}")
    print(f"最小值：{min(second_column)}")
    print(f"平均值：{statistics.mean(second_column)}")
    print(f"中位数：{statistics.median(second_column)}")
if __name__ == "__main__":
    main()
