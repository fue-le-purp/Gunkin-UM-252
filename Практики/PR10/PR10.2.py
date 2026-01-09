input_file = "Гунькин_УМ252_ввод2.txt"
output_file = "Гунькин_УМ252_вывод2.txt"

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

n = int(lines[0].strip())
matrix = []

for i in range(1, n + 1):
    row = list(map(int, lines[i].split()))
    matrix.append(row)

k = int(lines[n + 1].strip())

multiples = []

for row in matrix:
    for elem in row:
        if elem % k == 0:
            multiples.append(elem)

with open(output_file, "w", encoding="utf-8") as f:
    f.write(f"Количество элементов, кратных {k}: {len(multiples)}\n")
    if multiples:
        f.write(f"Наибольший из них: {max(multiples)}\n")
    else:
        f.write("Элементов, кратных k, нет.\n")
