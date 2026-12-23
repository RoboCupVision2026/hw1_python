"""最后剩下谁（原题第7题）。

233 个人围成一圈，从第 1 个人开始报数，报到 3 的人退出，
问最后留下的是原来第几号。
"""


def last_remaining(person_count, step):
    people = list(range(1, person_count + 1))
    index = 0

    while len(people) > 1:
        # 报到 step 的人的下标；退出一人后，该下标正好指向下一轮的起点。
        index = (index + step - 1) % len(people)
        people.pop(index)

    return people[0]


def main():
    result = last_remaining(233, 3)
    print(f"最后留下的是原来第 {result} 号。")


if __name__ == "__main__":
    main()
