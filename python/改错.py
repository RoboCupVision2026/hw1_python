if __name__ == "__main__":
    numbers = list(range(1000))
    for idx in range(len(numbers) - 1, -1, -1):
        if numbers[idx] % 2 == 1:
            numbers.pop(idx)
    print(len(numbers))
