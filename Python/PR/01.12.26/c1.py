"""
# Задания 1
x = {
    "name": "Анна",
    "age": 18,
    "x": "ИС-11"
}
print("Имя:", x["name"])
print("Возраст:", x["age"])
print("Группа:", x["x"])

# Задания 2
product = {
    "name": "Тетрадь",
    "price": 40
}
product["price"] = 55
product["count"] = 3
print(product)

# Задания 3
words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}
print(words.get("book"))
print(words.get("sun", "Перевод не найден"))

# Задания 4
backpack = {
    "тетрадь": 3,
    "ручка": 2,
    "яблоко": 1
}
del backpack["яблоко"]
print("яблоко" in backpack)
print(len(backpack))
"""
# Задания 5
prices = {
    "хлеб": 50,
    "молоко": 90,
    "сыр": 150
}

for product, price in prices.items():
    print(product, "}–", price, "руб")
