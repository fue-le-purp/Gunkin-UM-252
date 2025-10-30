while True:
    n = int(input("Введите двузначное число (или 0 для выхода): "))

    if n == 0:
        print("Выход из программы.")
        break

    if 10 <= abs(n) <= 99:
        if n // 10 == n % 10:
            print("Да")
        else:
            print("Нет")
    else:
        print("Введите именно двузначное число!")
