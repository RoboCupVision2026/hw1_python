# 姓名：朱大为
with open("test.txt", "r", encoding="ascii") as f:
    with open("copy_test.txt", "r", encoding="ascii") as new_f:
        count = 0
        same = True
        while True:
            line = f.readline()
            new_line = new_f.readline()
            if line == "" and new_line == "":
                break
            count += 1
            if line != new_line:
                print(f"第{count}行内容不相同")
                same = False
        if same:
            print("两个文件内容相同。")
