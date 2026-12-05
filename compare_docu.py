with open("test.txt","r",encoding="utf-8") as f1:
    lines1=f1.readlines()
with open("copy_test.txt","r",encoding="utf-8") as f2:
    lines2=f2.readlines()

diff_lines=[]
for i in range(max(len(lines1),len(lines2))):
    if i>=len(lines1):
        print(f"text.txt从{i+1}行开始多余")
    if i>=len(lines2):
        print(f"copy_test.txt从{i+1}行开始多余")
    if i < len(lines1) and i < len(lines2) and lines1[i] != lines2[i]:
        diff_lines.append(i+1)

if diff_lines:
    print("两文件在以下行数不同：")
    for line_num in diff_lines:
        print(f"第{line_num}行")
else:
    print("两文件完全相同")