from pathlib import Path
import random
def main():
    output_path = Path(__file__).resolve().with_name("data.txt")

    with output_path.open("w", encoding="utf-8") as file:
        for _ in range(100000):
            file.write(f"{random.randint(1, 100)}\n")

    print(f"已创建 {output_path}，共写入 100000 行随机整数。")


if __name__ == "__main__":
    main()
