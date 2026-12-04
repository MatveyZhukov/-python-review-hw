def get_max(nums):
    ''''''
    Возвращает максимальное значение из списка чисел. 
    ''''''
    if not nums: 
        return None

    maximum = nums[0]
    for n in nums:
        if n > maximum:
            maximum = n
    return maximum
    