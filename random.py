import random
with open("random.txt", "w") as f:
    for i in range(100000):
        num=random.randint(1,100)#write()只接受字符串类型
        f.write(str(num) + "\n")