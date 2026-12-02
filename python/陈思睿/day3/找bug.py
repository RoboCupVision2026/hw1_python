"""正序删除时，后面的元素会往前移，原先的循环范围又不会缩短，最终下标越界。
倒序删除时，已经移动的元素都在当前下标之后，后续访问的下标仍然有效。
"""

if __name__ == "__main__":
    numbers = list(range(1000))
    for idx in range(len(numbers) - 1, -1, -1):
        if numbers[idx] % 2 == 1:
            numbers.pop(idx)
    print(numbers)
