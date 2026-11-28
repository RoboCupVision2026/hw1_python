import random
import os
import string
row=int(input("请输入行数："))
with open("text.txt",'w') as f:
    for i in range(row):
        ch=""
        for j in range(20):
            ch+=random.choice(string.ascii_letters)
        f.write(ch+"\n")
with open("text.txt") as f:
    te=f.read()
with open("copy_test.txt",'w') as f:
    f.write(te)
