# 1. 组成三位数
nums = []
for i in range(1, 5):
    for j in range(1, 5):
        for k in range(1, 5):
            if i != j and i != k and j != k:
                nums.append(100 * i + 10 * j + k)

print(*nums)
print(f"共{len(nums)}个")

# 2. 排序
print("请输入三个整数，用空格或换行分隔")
nums = []
while len(nums) < 3:
    nums.extend(map(int, input().split()))
nums.sort()
print("从小到大：", *nums)

# 3. 斐波那契数列
a, b = 0, 1
fib = []
for i in range(20):
    fib.append(a)
    a, b = b, a + b
print("斐波那契数列前20项：", *fib)

# 4. 数字位数
s = input("请输入一个正整数，求位数和逆序：").strip().lstrip("0") or "0"
print("位数：", len(s))
print("逆序：", s[::-1])

# 5. 回文数
s = input("请输入一个正整数，判断是否为回文数：").strip().lstrip("0") or "0"
if s == s[::-1]:
    print("是回文数")
else:
    print("不是回文数")
