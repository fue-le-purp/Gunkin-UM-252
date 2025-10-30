n = int(input("Введите n: "))
sum_cubes = 0

for i in range(1, n + 1):
    sum_cubes += i**3
print(sum_cubes)
