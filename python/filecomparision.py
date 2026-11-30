with open("test.txt", "r", encoding="utf-8") as f1, open("copy_test.txt", "r", encoding="utf-8") as f2:
    lines1 = f1.readlines() # readlines：读取全部行，返回列表，每个元素是一行
    lines2 = f2.readlines()

max_len = max(len(lines1), len(lines2))
for idx in range(max_len):
    # 如果某文件行数更少，就用空字符串代替
    l1 = lines1[idx] if idx < len(lines1) else ""
    l2 = lines2[idx] if idx < len(lines2) else ""
    if l1 != l2:
        print(f"第 {idx+1} 行内容不同")
