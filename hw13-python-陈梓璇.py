f = open("test.txt", "r")
content = f.read()
f.close()

new_content = "python" + content + "python"

f = open("test.txt", "w")
f.write(new_content)
f.close()

print("修改成功")
