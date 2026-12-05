with open("test.txt", "r",encoding="utf-8") as f:#encoding="utf-8"是为了防止报错
    content=f.read()
new_content="python"+content+"content"
with open("test.txt", "w",encoding="utf-8") as f:
    f.write(new_content)