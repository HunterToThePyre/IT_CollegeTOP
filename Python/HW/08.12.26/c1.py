
# Задания 1
x = {"apple": 3, "pear": 5}
print(x)

# Задания 2
x1 = {"a": 10, "b": 20}
z = x1["a"] + x1["b"]
print(z)

# Задания 3
x2 = {"apple": 3, "pear": 5}
z1 = input("Введи ключ: ")

if z1 in x2:
    print("да")
else:
    print("нет")

# Задания 4
x3 = {"a": 1, "b": 2}
x4 = {"b": 3, "c": 4}
z2 = x3.copy()
z2.update(x4)
print(z2)

# Задания 5
x5 = {"a": 10, "b": 25, "c": 7}
z3 = 0
z4 = ""
for i, i1 in x5.items():
    if i1 > z3:
        z3 = i1
        z4 = i
print(z4)

# Задания 6
print("da")