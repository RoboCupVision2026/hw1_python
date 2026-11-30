with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read() # 把整个文件读到字符串里

new_content = "python" + content + "python" # 字符串拼接：开头加、结尾加

with open("test.txt", "w", encoding="utf-8") as f:
    f.write(new_content) # 覆盖写回原文件
print("已在开头和结尾添加python")
