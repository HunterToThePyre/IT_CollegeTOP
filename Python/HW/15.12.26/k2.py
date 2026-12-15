#  1. Ввод и вывод (сложная задача)
list1 = []
min_list = 100

for i in range(6):
    a = input("Введи строку: ").replace(" ", "")
    l = len(a)
    if l < min_list:
        min_list = l
    d = (a, l)
    list1.append(d)

print(list1)
print(min_list)

#  2. Условия и циклы
for i in range(1, 6):
    s = input("Введи знак (+, -, *, /) или q для выхода: ")
    if s == "q":
        break
    if s in ("+", "-", "*", "/"):
        X = float(input("Введи 1 число: "))
        Y = float(input("Введи 2 число: "))
        if s == "+":
            print(X + Y)
        elif s == "-":
            print(X - Y)
        elif s == "*":
            print(X * Y)
        elif s == "/":
            if Y != 0:
                print(X / Y)
            else:
                print("нельзя на 0")
    else:
        print("Нет знака")

#  3. Списки, кортежи и словари
storage = {
    "iphone 67": (10, 100000),
    "macbook": (10, 150000),
    "PS5 pro": (0, 300000)
}

while True:
    print("1. добавить", "2. удалить", "3. изменить цену", "4. сумма", "5. все товары", "0. выход", sep="\n")
    action = input("Введи номер: ")

    if action == "1":
        name = input("названия: ")
        count = int(input("количество: "))
        price = int(input("цена: "))
        storage[name] = (count, price)

    elif action == "2":
        name = input("названия: ")
        storage.pop(name)

    elif action == "3":
        name = input("названия: ")
        price = int(input("цена: "))
        data = list(storage[name])
        data[1] = price
        storage[name] = (data[0], data[1])

    elif action == "4":
        summa = 0
        for k, item in storage.items():
            summa += item[0] * item[1]
        print(summa)

    elif action == "5":
        for k, i in storage.items():
            print(k, i[0], i[1])

    elif action == "0":
        break

#  4. Функции
def lists(list1, list2):
    x = []
    x1 = []
    x2 = []

    for item in list1:
        if item in list2:
            if item not in x:
                x.append(item)
        else:
            if item not in x1:
                x1.append(item)
    for item in list2:
        if item not in list1 and item not in x2:
            x2.append(item)
    return x, x1, x2

list1 = ["apple", "banana", "cherry", "apple"]
list2 = ["banana", "date", "cherry", "elderberry"]
x, x1, x2 = lists(list1, list2)
print("Общие:", x)
print("Только в первом:", x1)
print("Только во втором:", x2)

#  6. Создание игр (часть 1)
import random

hp = 80
gol = 0
step = 0

while hp > 0 and gol < 100:
    step += 1
    print("Шаг", step)
    print("хп:", hp, "\nЗолото:", gol)
    print("1) Открыть сундук")
    print("2) Атаковать монстра")
    print("3) Отдохнуть")

    Y = input("Выбери 1-3: ")

    if Y == "1":
        gols = random.randint(5, 10)
        atak = random.randint(0, 25)
        gol += gols
        hp -= atak
        print("Открыл сундук: Золото", gols, "Потеряно хп:", atak)

    elif Y == "2":
        gols = random.randint(10, 25)
        atak = random.randint(10, 30)
        gol += gols
        hp -= atak
        print("Сразился с монстром: Золота", gols, "Урон:", atak)

    elif Y == "3":
        heal = random.randint(10, 20)
        hp += heal
        print("Отдохнул +хп на:", heal)

    else:
        print("Выбери от 1 до 3")
        step -= 1

print("Конец")
if hp <= 0:
    print("Поражение")
else:
    print("Победа:", gol, "золота.")
print("Шагов сделано:", step)
if step >= 10:
    print("Долго ты собирал. Гони все 100 золотых!")

#  6. Создание игр (часть 2)
wor = ["сундук", "золото", "отдохнуть", "монстр", "шагов"]
s_wor = random.choice(wor)
steps = 6
us_let = []
cur_wor = ["*"] * len(s_wor)

while steps > 0 and "*" in cur_wor:
    print("Слово:", cur_wor)
    print("Осталось попыток:", steps)
    print("Есть буквы:", us_let)
    let = input("Введи букву: ")

    if let in us_let:
        print("Эта буква уже была")
    else:
        us_let.append(let)
        if let in s_wor:
            print("Есть такая буква")
            for i in range(len(s_wor)):
                if s_wor[i] == let:
                    cur_wor[i] = let
        else:
            print("Такой буквы нет.")
            steps -= 1

if "*" not in cur_wor:
    print("Победа! Слово:", s_wor)
else:
    print("Поражение! Было:", s_wor)
