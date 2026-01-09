n = int(input("Введите порядок матрицы n: "))

print("Введите матрицу построчно:")
matrix = []
for i in range(n):
    row = list(map(float, input().split()))
    matrix.append(row)

max_val = abs(matrix[0][0])
max_i, max_j = 0, 0

for i in range(n):
    for j in range(n):
        if abs(matrix[i][j]) > max_val:
            max_val = abs(matrix[i][j])
            max_i, max_j = i, j

print(f"\nНаибольший по модулю элемент: {matrix[max_i][max_j]}")
print(f"Его позиция: строка {max_i}, столбец {max_j}")

new_matrix = []

for i in range(n):
    if i == max_i:
        continue
    new_row = []
    for j in range(n):
        if j == max_j:
            continue
        new_row.append(matrix[i][j])
    new_matrix.append(new_row)

print("\nМатрица порядка n-1:")
for row in new_matrix:
    print(*row)
