from itertools import zip_longest

with open("test.txt", encoding="utf-8") as f:
    a = f.read().splitlines()
with open("copy_test.txt", encoding="utf-8") as f:
    b = f.read().splitlines()

diff = []
for i, (x, y) in enumerate(zip_longest(a, b), 1):
    if x != y:
        diff.append(i)

if diff:
    print("不同的行号：", *diff)
else:
    print("两个文件内容相同")
