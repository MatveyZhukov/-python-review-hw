def  sum_positive(numbers):
     """
    Вычисляет сумму всех положительных чисел в списке.
     """
    total = 0
    for n in numbers:
        if n > 0:
            total = total + n
    return total
