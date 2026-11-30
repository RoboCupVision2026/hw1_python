x = int(input("请输入第一个数："))
y = int(input("请输入第二个数："))
z = int(input("请输入第三个数："))

numbers = [x, y, z]

numbers.sort()

print("从小到大排序：", numbers[0], numbers[1], numbers[2])