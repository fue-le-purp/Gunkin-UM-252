n = int(input("Введите n: "))
sum_fact = 0
fact = 1

for i in range(1, n + 1):
    fact *= i
    sum_fact += fact
print(sum_fact)
