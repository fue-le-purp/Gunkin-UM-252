input_file = "Гунькин_УМ252_ввод.txt"
output_file = "Гунькин_УМ252_вывод.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

n = int(lines[0].strip())
matrix = []

for i in range(1, n + 1):
    row = list(map(float, lines[i].split()))
    matrix.append(row)

max_val = abs(matrix[0][0])
max_i, max_j = 0, 0

for i in range(n):
    for j in range(n):
        if abs(matrix[i][j]) > max_val:
            max_val = abs(matrix[i][j])
            max_i, max_j = i, j

new_matrix = []

for i in range(n):
    if i == max_i:
        continue
    row = []
    for j in range(n):
        if j == max_j:
            continue
        row.append(matrix[i][j])
    new_matrix.append(row)

with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"Максимальный по модулю элемент: {matrix[max_i][max_j]}\n")
    f.write(f"Позиция: строка {max_i}, столбец {max_j}\n\n")
    f.write("Матрица порядка n-1:\n")
    for row in new_matrix:
        f.write(" ".join(map(str, row)) + "\n")

