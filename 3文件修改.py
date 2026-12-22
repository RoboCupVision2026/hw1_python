from pathlib import Path
BASE= Path(__file__).resolve().parent
def main():
    test_path = BASE/ "test.txt"
    content = test_path.read_text(encoding="utf-8")
    test_path.write_text(f"python\n{content}\npython", encoding="utf-8")
    print(f"已修改 {test_path}。")
if __name__ == "__main__":
    main()
