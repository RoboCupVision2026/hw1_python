import os
import random
mulu=os.path.dirname(os.path.abspath(__file__))
img=os.path.join(mulu,"img")
os.makedirs(img,exist_ok=True)
name=set()
while len(name)<100:
    mc="".join(random.choices("abcdefghi123456",k=4))+'.png'
    name.add(mc)
for mc in name:
    lujing=os.path.join(img,mc)
    f=open(lujing,'w')
    f.close()