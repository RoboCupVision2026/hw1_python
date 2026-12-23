with open("test.txt", "r") as f1:
    lines1 = f1.readlines()
with open("copy_test.txt", "r") as f2:
    lines2 = f2.readlines()

n = max(len(lines1), len(lines2))
for i in range(n):
    if i >= len(lines1) or i >= len(lines2) or lines1[i] != lines2[i]:
        print("第", i + 1, "行不同")
