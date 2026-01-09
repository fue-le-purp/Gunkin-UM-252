N = int(input("Введите количество элементов массива: "))

array = []
print("Введите элементы массива:")
for i in range(N):
    x = float(input(f"Элемент {i+1}: "))
    array.append(x)

min_abs = min(array, key=abs)

print(f"\nМинимальный по модулю элемент: {min_abs}")

print("Массив в обратном порядке:")
print(array[::-1])
