f = float(input("Введите f: "))
v = float(input("Введите v: "))
k = float(input("Введите k: "))

if f < 4 and v > 6:
    S = f + v
elif v < 6:
    S = k**2
else:
    S = 2 * v

print(f"S = {S}")
