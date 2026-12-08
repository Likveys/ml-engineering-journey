# Часть 1.
candies = 17
children = 5

leftover = candies % children
print(leftover)

first = 1.5
second = 2.0

average = (first + second) / 2
print(average)

name = "Alice"
message = "Hello, " + name + "!"
print(message)

age = 20
is_adult = age >= 18
print(is_adult)

city = None
if city is None:
    print("City is not specified.")
# list - изменяемый список. Подходит, когда нужно хранить несколько элементов и добавлять или удалять их.
tasks = ["task1", "task2", "task3"]
tasks.append("task4")
print(tasks)
# tuple - неизменяемая последовательность. Подходит, когда нужно хранить несколько элементов, которые не будут изменяться.
point = (10, 25)
x = point[0]  # первый элемент кортежа
y = point[1]  # второй элемент кортежа
print("Координаты:", x, y)
# dict — пары «ключ — значение». Подходит для описания объекта с именованными свойствами: например, книги, пользователя или товара.
book = {"title": "Python Programming", "author": "John Doe", "year": 2021}
print(book["title"])  # выводит "Python Programming"
# set — множество уникальных значений. Подходит, когда нужно убрать повторы или проверить, встречалось ли значение.
participants = [12, 15, 12, 18, 15]
unique_participants = set(participants)
print(unique_participants)  # выводит {12, 15, 18}

# Задачи на закрепление материала
book_pages = 350
tempature = 18.5
name = "User name"
answer = "да"
has_ticket = answer == "да"
print(has_ticket)  # True при вводе «да», иначе False
print(type(has_ticket))  # <class 'bool'>
byus = ["potato", "carrot", "onion"]
byus.append("cabbage")
print(byus)
data_products = {
    "product1": {"name": "Apple", "price": 1.2, "quantity": 10},
    "product2": {"name": "Banana", "price": 0.8, "quantity": 15},
}
print(data_products["product1"])
tags = ["ml", "python", "ml", "numpy"]
unique_tags = list(set(tags))

# Часть 2.
while answer not in ("да", "нет"):
    answer = input("Попробуй ещё раз (да/нет): ").strip().lower()
    if answer == "да":
        print("Вы можете войти.")
    elif answer == "нет":
        print("Вход запрещен.")
    else:
        print("Введите корректный ответ: 'Да' или 'Нет'.")
# for, while, range - циклы. for используется для перебора элементов в коллекции, while выполняется, пока условие истинно, range генерирует последовательность чисел.
cart = ["apple", "banana", "orange"]
for product in cart:
    print(product)
for attempt in range(1, 4):
    print(
        "Попытка", attempt
    )  # По очереди выводит "Попытка 1", "Попытка 2", "Попытка 3"
# break и continue — как управлять циклом
products = ["хлеб", "", "сыр", "стоп", "яблоки"]
for product in products:
    if product == "":
        continue  # Пропускаем пустой продукт
    if product == "стоп":
        break  # Прерываем цикл при нахождении винограда
    print(product)
# enumerate — элемент вместе с его номером
names = ["Alex", "John", "Mike"]
for index, name in enumerate(names, start=1):
    print(f"Индекс: {index}, Имя: {name}")
# zip — элементы двух последовательностей попарно
names = ["Alex", "John", "Mike"]
scores = [12, 9, 15]
for name, score in zip(names, scores):
    print(f"Имя: {name}, Баллы: {score}")
