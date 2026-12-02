# Проект FitLife - MVP версия 1.0

# Воды на кг в мл
WATER_PER_KG = 30
GRAM_IN_KG = 1000

# Заглушки разделители
SEP_BIG = (("-" * 15) + ("=" * 30) + ("-" * 15))
SEP_SMALL = (("-" * 3) + ("=" * 5) + ("-" * 3))

# Получение имени и возраста
print(SEP_BIG)
print(f"""{SEP_SMALL} Приветствую! Бот FitLife готов помочь!
{SEP_BIG}""")
ask_name = input(f"{SEP_SMALL} Как Вас зовут?: ")
user_name = ask_name.capitalize()
print(SEP_BIG)


while True:
    try:
        ask_age = input(f"{SEP_SMALL} Сколько Вам лет, {user_name}?: ")
        user_age = float(ask_age)
        break
    except ValueError:
        print(f"""{SEP_BIG}
{SEP_SMALL} Неверный формат ввода!
{SEP_BIG}""")

user_age = int(user_age)

# Сбор данных
print(f"""{SEP_BIG}
{SEP_SMALL} Уточним информацию для расчётов
{SEP_BIG}""")


while True:
    try:
        ask_weight = input(f"{SEP_SMALL} Укажите свой вес в киллограммах: ")
        user_weight = float(ask_weight)
        break
    except ValueError:
        print(f"""{SEP_BIG}
{SEP_SMALL} Неверный формат ввода!
{SEP_BIG}""")

user_weight = round(user_weight, 2)
print(SEP_BIG)


while True:
    try:
        ask_height = input(f"{SEP_SMALL} Укажите свой рост в метрах: ")
        user_height = float(ask_height)
        break
    except ValueError:
        print(f"""{SEP_BIG}
{SEP_SMALL} Неверный формат ввода!
{SEP_BIG}""")

user_height = round(user_height, 2)

# Расчёт ИМТ: вес / рост в квадрате
bmi = round((user_weight * 100) / ((user_height ** 2) * 100), 1)
# Расчёт воды: вес * 30 мл
water_needed = round((user_weight * WATER_PER_KG) / GRAM_IN_KG, 1)

# Вывод результата: Имя, Возраст, ИМТ, Норма воды.
print(SEP_BIG)
print(f"{SEP_SMALL} Вот Ваш результат, {user_name}!")
print(SEP_BIG)
print(f"{SEP_SMALL} Ваш возраст -------------------- {user_age}")
print(f"{SEP_SMALL} Ваш Индекс Массы Тела ---------- {bmi}")
print(f"{SEP_SMALL} Норма потребление воды в день -- {water_needed} л")
print(SEP_BIG)
print(f"{SEP_SMALL} Не забывайте думать о себе! Приятного дня.")
print(SEP_BIG)
