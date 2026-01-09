def product(arr):
    result = 1
    for x in arr:
        result *= x
    return result

arrays = []

for i in range(1, 4):
    print(f"Введите 5 целых чисел для массива {i} через пробел:")
    arr = list(map(int, input().split()))
    arrays.append(arr)

for i, arr in enumerate(arrays, start=1):
    prod = product(arr)
    avg = sum(arr) / len(arr)
    print(f"\nМассив {i}: {arr}")
    print(f"Произведение элементов: {prod}")
    print(f"Среднее арифметическое: {avg}")
