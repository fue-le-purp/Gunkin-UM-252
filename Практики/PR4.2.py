A = int(input("Введите A: "))
B = int(input("Введите B: "))

i = A
if A < B:
    while i <= B:
        print(i, end=" ")
        i += 1
else:
    while i >= B:
        print(i, end=" ")
        i -= 1
