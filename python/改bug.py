#问题在于从前往后删元素会使得列表长度发生变化，导致索引错误。解决方法是从后往前删除元素，或者使用列表推导式创建一个新的列表。
numbers = list(range(1000))

for idx in range(len(numbers) - 1, -1, -1):
    if numbers[idx] % 2 == 1:
        numbers.pop(idx)

print(numbers)

numbers = list(range(1000))

numbers = [x for x in numbers if x % 2 == 0]

print(numbers)