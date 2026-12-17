#  Задания 1
t = input("Введите числа: ")
w = t.split()
n = []
for w in w:
    n.append(int(w))
u = set(n)
print(u)

#  Задания 2
def get(s1, s2):
    return s1 & s2
fi_s = {1, 2, 3, 4, 5, 10}
se_s = {3, 4, 5, 6, 7, 10}
r = get(fi_s, se_s)
print(r)

#  Задания 3
s1 = {1, 2, 3, 4, 10 ,100}
s2 = {3, 4, 5, 11, 111}
s = s1 | s2
print(s)

#  Задания 4
def r(a, b):
    return a - b
a = {1, 2, 3, 4, 11, 12}
b = {3, 4, 5, 6, 10, 10}
print(r(a, b))

