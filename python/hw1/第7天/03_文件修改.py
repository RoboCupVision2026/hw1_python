with open("test.txt", "r+", encoding="utf-8", newline="") as f:
    text = f.read()
    f.seek(0)
    f.write("python" + text + "python")
