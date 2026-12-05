import os
import random

#生成文件
i=int(input("请输入文件个数："))
j=int(input("请输入文件行数："))
#创建文件
os.makedirs("test",exist_ok=True)
for k in range(i):
    file=os.path.join("test","test"+str(k)+".txt")
    with open(file,"w",encoding="utf-8") as f:
        for l in range(j):
            line_len=random.randint(1,10)
            line_content=""
            for m in range(line_len):
                ascii_code=random.randint(32,126)
                line_content=line_content+chr(ascii_code)
            f.write(line_content+"\n")
#修改文件内容
for file in os.listdir("test"):
    with open(os.path.join("test",file),"r",encoding="utf-8") as f:
        lines=f.readlines()
        new_lines=[]
        for line in lines:
            new_line=line.strip()+"-python"+"\n"
            new_lines.append(new_line)
    with open(os.path.join("test",file),"w",encoding="utf-8") as f:
        f.writelines(new_lines)
#修改文件名
    new_file=file+"-python"
    os.rename(os.path.join("test",file), os.path.join("test",new_file))