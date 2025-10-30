N = int(input("Введите N: "))
a, b = 0, 1
sum_fib = 0
count = 0

while count < N:
    sum_fib += a
    a, b = b, a + b
    count += 1
print(sum_fib)
