"""找bug（原题第6题）。

原代码的目的是删除列表中所有的奇数：

    if __name__ == "__main__":
        list = list(range(1000))
        for idx in range(len(list)):
            if list[idx] % 2 == 1:
                list.pop(idx)

Bug 说明：
1. 在正序遍历时使用 pop 删除当前元素，后面的元素会整体前移，
   下一轮 idx 已经跳过了一个元素，导致部分奇数没有被删除。
2. range(len(numbers)) 的长度在循环开始时就固定了，而列表会不断变短，
   最后访问 idx 时会发生 IndexError（列表索引越界）。
3. 变量名 list 覆盖了 Python 内置的 list 类型，不是本题崩溃的直接原因，
   但属于不好的命名习惯。

改正方法：倒序遍历，或者生成一个新列表。下面采用倒序遍历，在原列表上删除。
"""


def remove_odds(numbers):
    # 从后往前删除，删除后面的元素不会影响前面尚未检查的下标。
    for index in range(len(numbers) - 1, -1, -1):
        if numbers[index] % 2 == 1:
            numbers.pop(index)


def main():
    numbers = list(range(1000))
    remove_odds(numbers)

    assert len(numbers) == 500
    assert all(number % 2 == 0 for number in numbers)

    print(f"删除奇数后共有 {len(numbers)} 个元素：")
    print(numbers)


if __name__ == "__main__":
    main()
