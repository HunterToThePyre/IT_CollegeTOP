
# Задания 1
def v():
    print("“Don't let the noise of others' opinions ")
    print("drown out your own inner voice.”")
    print("                                 Steve Jobs")
v()

# Задание 2
def x(x1, x2):
    z1 = min(x1, x2)
    z2 = max(x1, x2)

    for i in range(z1 + 1, z2):
        if i % 2 != 0:
            print(i, end=", ")
    print()
x(2, 10)
# Задание 3
def x2(z1, z2, z3):
    if z2 == "x1":
        print(z3 * z1)
    elif z2 == "y1":
        for _ in range(z1):
            print(z3)
    else:
        print("Неверное направление x1 и y1.")
x2(5, "x1", "@")
x2(5, "y1", "#")

# Задания 4
def a(a, aa, aaa, aaaa):
    return max(a, aa, aaa, aaaa)
print(a(10, 45, 3, 27))

# Задания 5
def v3(x1, x2):
    z1 = min(x1, x2)
    z2 = max(x1, x2)
    return sum(range(z1, z2 + 1))
print(v3(1, 5))

# Задания 6
def v4(x1):
    if x1 < 2:
        return False
    for i in range(2, int(x1 ** 0.5) + 1):
        if x1 % i == 0:
            return False
    return True
print(v4(17))
print(v4(15))
# Задания 7
def v5(x1):
    if not (100000 <= x1 <= 999999):
        return False
    digits = [int(d) for d in str(x1)]
    return sum(digits[:3]) == sum(digits[3:])
print(v5(123420))
print(v5(723422))
