print("Введите 10 элементов массива A:")
A = []
for i in range(10):
    A.append(float(input(f"A[{i}]: ")))

print("\nВведите 10 элементов массива B:")
B = []
for i in range(10):
    B.append(float(input(f"B[{i}]: ")))

print("\nИсходный массив A:", A)
print("Исходный массив B:", B)

A, B = B, A

print("\nПреобразованный массив A:", A)
print("Преобразованный массив B:", B)
