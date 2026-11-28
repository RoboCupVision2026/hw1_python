import random
import os
import string
with open("text.txt",'r+') as f:
    data=f.read()
    pos=f.tell()
    f.seek(0)
    f.write("python"+data)
    f.seek(0,2)
    f.write("python")