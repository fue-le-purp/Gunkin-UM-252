def find_second_max(max1=0, max2=0):
    x = int(input())
    if x == 0:
        return max2
    if x > max1:
        return find_second_max(x, max1)
    elif x > max2:
        return find_second_max(max1, x)
    else:
        return find_second_max(max1, max2)

print(find_second_max())
