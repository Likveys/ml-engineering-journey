# 6. Пять задач для самостоятельного решения
# Для каждой задачи есть пример, по которому можно проверить свою программу.
# 1. Калькулятор. Запроси два числа и знак операции (+, -, *, /). Преобразуй введённые числа с помощью float() и выбери действие через if / elif / else. Проверь три случая: 8 / 2 даёт 4.0, при 8 / 0 появляется сообщение о делении на ноль, при неизвестном знаке — сообщение о неизвестной операции.
# 2. Максимум и минимум. Для списка [-8, -3, -12, -5] найди оба значения циклом for, без min() и max(). Начни с первого элемента списка и сравнивай с ним остальные. Должны получиться максимум -3 и минимум -12. Подумай, почему начальное значение 0 здесь подвело бы.
# 3. Среднее значение. Посчитай среднее для [2, 4, 9]. Заведи total = 0, прибавь каждое число в цикле и раздели сумму на len(numbers). Ожидается 5.0. Для пустого списка выведи сообщение «Нет чисел».
# 4. Удаление дубликатов с сохранением порядка. Из ["ml", "python", "ml", "numpy", "python"] получи ["ml", "python", "numpy"]. Используй seen = set() для проверки, встречался ли тег, и result = [] для результата. Новый тег добавляй в seen через .add(), а в result — через знакомый тебе .append().
# 5. Подсчёт слов. Для строки "Кот спит кот" получи {"кот": 2, "спит": 1}. Возьми строку без знаков препинания. Вызов .lower().split() даст список слов в нижнем регистре. Пройди по нему циклом. Когда слово встречается впервые, запиши в словарь 1, а при повторе увеличь счётчик.
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
operation = input("Введите знак операции (+, -, *, /): ")
if operation == "+":
    result = a + b
    print(f"Результат: {result}")
elif operation == "-":
    result = a - b
    print(f"Результат: {result}")
elif operation == "*":
    result = a * b
    print(f"Результат: {result}")
elif operation == "/":
    if b == 0:
        print("Ошибка: деление на ноль.")
    else:
        result = a / b
        print(f"Результат: {result}")
# 2 задание.
spisok = [-8, -3, -12, -5]
for i in range(len(spisok)):
    if i == 0:
        maximum = spisok[i]
        minimum = spisok[i]
    else:
        if spisok[i] > maximum:  # noqa: PLR1730
            maximum = spisok[i]
        if spisok[i] < minimum:  # noqa: PLR1730
            minimum = spisok[i]
print(f"Максимум: {maximum}, Минимум: {minimum}")
# 3 задание.
numberses = []
numbers = [2, 4, 9]
total = 0
for number in numberses:
    total += number
if len(numberses) > 0:
    average = total / len(numberses)
    print("Среднее значение:", average)
if len(numberses) <= 0:
    print("Нет чисел")
# 4 задание.
coders = ["ml", "python", "ml", "numpy", "python"]
seen = set()
result = []
for coder in coders:
    if coder not in seen:
        seen.add(coder)
        result.append(coder)
print(result)
# 5 задание.
hash = "Кот спит кот"
words = hash.lower().split()
for index, word in enumerate(words, start=2):
    if index == 2:
        word_count = {word: 1}
    else:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
print(word_count)
