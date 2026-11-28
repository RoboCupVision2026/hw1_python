with open ("text.txt") as f1, open("copy_text.txt") as f2:
    lines1,lines2 = f1.readlines(), f2.readlines()
    for i,(l1,l2) in enumerate(zip(lines1,lines2)):
        if l1 != l2:
            print(f"the number of the different line: {i+1}")