import random
import os
import string
with open("text.txt","r") as f:
    a=f.readlines()
with open("copy_test.txt","r") as f:
    b=f.readlines()
l=max(len(a),len(b))
for i in range(l):
    if(i<len(a)):
        x=a[i]
    else:
        x=""
    if(i<len(b)):
        y=b[i]
    else:
        y=""
    if(x!=y):
        print("第",i+1,"行不同\n")