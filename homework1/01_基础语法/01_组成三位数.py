"""
第 1 题：组成三位数

题面来源：python/aeec1a90d219b99c9e3947c5173b0cd6.png（日期：第 1 天 · 第一题）
----------------------------------------------------------------------
题目：
    有四个数字：1、2、3、4，能组成多少个互不相同且无重复数字的三位数？各是多少？
    程序分析：可填在百位、十位、个位的数字都是 1、2、3、4。组成所有的排列后
    再删掉不满足条件的排列（for 循环 + if 条件判断）。

要求：
    - 只用标准库；
    - 先打印总个数，再打印所有满足条件的三位数（可排序后输出）；
    - 提示：`itertools.permutations` 或三重 for 循环都可以。
"""


def solve():
    cnt = 0
    book = []
    legal = (1,2,3,4)
    for i in range(1000):
        if i < 100:
            book.append(0)
            continue
        i1 = i // 100
        i2 = (i - i1 * 100) // 10
        i3 = i - i1 * 100 - i2 * 10
        if i1 in legal and i2 in legal and i3 in legal and i1 != i2 and i2 != i3 and i3 != i1:
            book.append(1)
            cnt +=1
        else:
            book.append(0)
    print(cnt)
    for i in range(100,1000):
        if book[i] == 1:
            print(i)

if __name__ == "__main__":
    solve()
