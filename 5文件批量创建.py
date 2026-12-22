from pathlib import Path
import random
BASE= Path(__file__).resolve().parent
CHARACTERS = "".join(chr(code) for code in range(32, 127))
def main():
    file_count = int(input("请输入要创建的文件数量："))
    line_count = int(input("请输入每个文件的行数："))
    if file_count < 1 or line_count < 1:
        raise ValueError("文件数量和行数都必须大于 0。")
    test_dir = BASE/ "test"
    test_dir.mkdir(exist_ok=True)
    for file_index in range(1, file_count + 1):
        lines = [
            "".join(random.choices(CHARACTERS, k=20))
            for _ in range(line_count)
        ]
        file_path = test_dir / f"file_{file_index}.txt"
        file_path.write_text("\n".join(lines), encoding="utf-8")
    for file_path in list(test_dir.iterdir()):
        if not file_path.is_file():
            continue
        lines = file_path.read_text(encoding="utf-8").splitlines()
        new_lines = [line + "-python" for line in lines]
        file_path.write_text("\n".join(new_lines), encoding="utf-8")
        file_path.rename(file_path.with_name(file_path.name + "-python"))
    print(f"已处理 {test_dir} 中的 {file_count} 个文件。")
if __name__ == "__main__":
    main()
