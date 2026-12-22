from pathlib import Path
import random
import shutil
BASE= Path(__file__).resolve().parent
CHARACTERS = "".join(chr(code) for code in range(32, 127))
def main():
    line_count = int(input("请输入要生成的行数："))
    if line_count < 1:
        raise ValueError("行数必须大于 0。")
    lines = [
        "".join(random.choices(CHARACTERS, k=20))
        for _ in range(line_count)
    ]

    test_path = BASE/ "test.txt"
    copy_path = BASE/ "copy_test.txt"
    test_path.write_text("\n".join(lines), encoding="utf-8")
    shutil.copyfile(test_path, copy_path)
    print(f"已生成 {test_path}，并复制为 {copy_path}。")
if __name__ == "__main__":
    main()
