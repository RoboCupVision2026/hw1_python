import os
import random
mulu=os.path.dirname(os.path.abspath(__file__))
img=os.path.join(mulu,"img")
names=os.listdir(img)
suiji=random.sample(names,50)
for j in suiji:
    a=os.path.join(img,j)
    mingzi,geshi1=os.path.splitext(j)
    b=os.path.join(img,mingzi+".jpg")
    os.rename(a,b)
