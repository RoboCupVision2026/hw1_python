f1 = open("test.txt", "r")
lines1 = f1.readlines()
f1.close()

f2 = open("copy_test.txt", "r")
lines2 = f2.readlines()
f2.close()

min_len = min(len(lines1), len(lines2))

found_diff = False

for i in range(min_len):
    if lines1[i] != lines2[i]:
        print("第", i+1, "行内容不同")
        found_diff = True

if len(lines1) != len(lines2):
    print("两个文件行数不同")
    found_diff = True

if not found_diff:
    print("两个文件内容相同")
