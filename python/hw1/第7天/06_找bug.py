nums = list(range(1000))

# 正着删时，后面的元素会前移，容易跳过元素。
# range 的范围却没变，继续按原下标访问会越界，所以从后往前删。
for i in range(len(nums) - 1, -1, -1):
    if nums[i] % 2 == 1:
        nums.pop(i)

print(nums)
