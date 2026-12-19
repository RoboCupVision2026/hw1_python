import os
import random
with open('D:\\random number.txt','w') as f:
    for i in range(100000):
        n=random.randint(1,100)
        f.write(str(n)+'\n')