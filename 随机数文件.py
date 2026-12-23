import os
import random
mulu=os.path.dirname(os.path.abspath(__file__))
lujing=os.path.join(mulu,"data.txt")
with open(lujing,'w') as f:
    for i in range(100000):
        n=random.randint(1,100)
        f.write(str(n)+'\n')