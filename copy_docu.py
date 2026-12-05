import random
import shutil

#生成文件
i=int(input("请输入文件行数："))
file=open("test.txt","w")

for j in range(i):
    line_len=random.randint(1,10)
    line_content=""
    for k in range(line_len):
        ascii_code=random.randint(32,126)
        line_content=line_content+chr(ascii_code)
    file.write(line_content+"\n")
file.close()

#copy
shutil.copy("test.txt","copy_test.txt")

#手写
#with open("test.txt","r") as f1:
#    content=f1.readlines()
#with open("copy_test.txt","w") as f2:
#    f2.writelines(content)