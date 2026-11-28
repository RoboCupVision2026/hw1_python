import random
f = open("data.txt", "w")
for i in range(100000):
    n = random.randint(1, 100)
    f.write(str(n) + "\n")
f.close()
