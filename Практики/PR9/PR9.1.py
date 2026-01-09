def remainder(a, b):
    if a < b:
        return a
    return remainder(a - b, b)

a = int(input("Введите число a: "))
b = int(input("Введите число b: "))

print("Остаток от деления a на b:", remainder(a, b))
