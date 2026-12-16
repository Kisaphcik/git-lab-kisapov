def f1():
    a = [2, 5, 8, 11, 14]


    d = a[1] - a[0]
    is_progression = True

    for i in range(2, len(a)):
        if a[i] - a[i - 1] != d:
            is_progression = False
            break

    print(d if is_progression else 0)

def f2():
    a = [2, 5, 8, 11, 14]


    d = a[1] - a[0]
    is_progression = True

    for i in range(2, len(a)):
        if a[i] - a[i - 1] != d:
            is_progression = False
            break

    print(d if is_progression else 0)

def f3():
    a = [1, 2, 3, 4, 5, 6, 7]

    K = 2
    L = 5

    a[K - 1 : L] = a[K - 1 : L][::-1]

    print(a)
