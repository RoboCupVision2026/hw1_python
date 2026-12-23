import os
mulu=os.getcwd()
address=os.path.join(mulu,"test.txt")
with open(address,'r+') as f:
    content=f.read()
    print(content)
    f.seek(0,0)
    f.write("python"+content+"python")