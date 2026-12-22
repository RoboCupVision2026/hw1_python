from pathlib import Path
import random
import string
def main():
    image_dir = Path(__file__).resolve().with_name("img")
    image_dir.mkdir(exist_ok=True)

    characters = string.ascii_uppercase + string.digits
    file_names = set()
    while len(file_names) < 100:
        name = "".join(random.choices(characters, k=4))
        file_names.add(f"{name}.png")

    for file_name in file_names:
        (image_dir / file_name).touch()
    print(f"已在 {image_dir} 中创建 100 个不同名称的 PNG 文件。")
if __name__ == "__main__":
    main()
