import random
import string

n = int(input())

f1 = open("test.txt","w")
for i in range(n):
    line = ""
    for j in range(10):
        line = line + random.choice(string.ascii_letters)

    f1.write(line + "\n")
f1.close()

f_old = open("test.txt", "r")
f_new = open("copy_test.txt", "w")

for line in f_old:
    f_new.write(line)

f_old.close()
f_new.close()

print("复制完成")
