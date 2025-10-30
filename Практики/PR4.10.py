N = int(input("Введите N: "))
K = int(input("Введите K: "))
a, b = 0, 1
sum_fib = 0

for i in range(1, N + K):
    if i >= K:
        sum_fib += a
    a, b = b, a + b
print(sum_fib)
