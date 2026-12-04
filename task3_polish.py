def filter_even(nums):
     """
    Фильтрует список и возвращает только чётные числа.
     """
    res = []
    for n in nums:
        if n % 2 == 0:
            res.append(n)
    return res
