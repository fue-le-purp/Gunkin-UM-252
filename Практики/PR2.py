import math

x = float(input("Введите значение x: "))
y = float(input("Введите значение y: "))
z = float(input("Введите значение z: "))

s = abs((x**(y / x)) - ((y / x) ** (1/3))) + (y - x) * ((math.cos(y) - (z / (y - x))) / (1 + (y - x)**2))

print("Результат вычисления s = {0:.2f}".format(s))
