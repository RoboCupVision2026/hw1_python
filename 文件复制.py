import os
import random
i=int(input())
workmulu=os.getcwd()
lujing=os.path.join(workmulu,"test.txt")
with open(lujing,'w') as f1:
    for n in range(i):
        a=chr(random.randint(32,126))
        f1.write(a+'\n')
copy_lujing=os.path.join(workmulu,"copy_test.txt")
with open(lujing,'r') as f1:
    a=f1.read()
    with open(copy_lujing,'w') as f2:
        f2.write(a)