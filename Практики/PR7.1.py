def sum_of_digits(n):
    return sum(int(d) for d in str(n))

n = int(input("Введите число: "))

count = 0
while n > 0:
    n = n - sum_of_digits(n)
    count += 1

print("Количество действий:", count)
