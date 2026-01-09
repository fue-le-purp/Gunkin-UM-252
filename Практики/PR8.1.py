n = int(input("Введите размер квадратной матрицы n: "))

print("Введите элементы матрицы построчно:")
matrix = []
for i in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)

k = int(input("Введите число k: "))

multiples = []

for row in matrix:
    for elem in row:
        if elem % k == 0:
            multiples.append(elem)

print("\nКоличество элементов, кратных k:", len(multiples))

if multiples:
    print("Наибольший из них:", max(multiples))
else:
    print("Элементов, кратных k, нет.")
