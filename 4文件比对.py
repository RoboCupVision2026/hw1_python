from itertools import zip_longest
from pathlib import Path
BASE= Path(__file__).resolve().parent
def main():
    test_path = BASE/ "test.txt"
    copy_path = BASE/ "copy_test.txt"
    test_lines = test_path.read_text(encoding="utf-8").splitlines()
    copy_lines = copy_path.read_text(encoding="utf-8").splitlines()
    different_lines = []
    for line_number, (left, right) in enumerate(
        zip_longest(test_lines, copy_lines), start=1
    ):
        if left != right:
            different_lines.append(line_number)
    if different_lines:
        print(f"内容不同的行号：{different_lines}")
    else:
        print("两个文件的所有行内容均相同。")
if __name__ == "__main__":
    main()
