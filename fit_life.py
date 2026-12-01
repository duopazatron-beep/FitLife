# Проект FitLife - MVP версия 1.0

# Воды на кг в мл
WATER_PER_KG = 30

# Заглушки разделители
sep_big = (("-" * 15) + ("=" * 30) + ("-" * 15))
sep_small = (("-" * 3) + ("=" * 5) + ("-" * 3))

# Получение имени и возраста
print(sep_big)
print(f"""{sep_small} Приветствую! Бот FitLife готов помочь!
{sep_big}""")
ask_name = input(f"{sep_small} Как Вас зовут?: ")
user_name = ask_name.capitalize()
print(sep_big)

while True:

        try:

            ask_age = input(f"{sep_small} Сколько Вам лет, {user_name}?: ")
            user_age = float(ask_age)
            break

        except ValueError:

            print(f"""{sep_big}
{sep_small} Неверный формат ввода!
{sep_big}""")
user_age = int(user_age)

# Сбор данных
print(f"""{sep_big}
{sep_small} Уточним информацию для расчётов
{sep_big}""")

while True:

        try:

            ask_weight = input(f"{sep_small} Укажите свой вес в киллограммах: ")
            user_weight = float(ask_weight)
            break

        except ValueError:

            print(f"""{sep_big}
{sep_small} Неверный формат ввода!
{sep_big}""")
user_weight = round(user_weight, 2)
print(sep_big)

while True:

        try:

            ask_height = input(f"{sep_small} Укажите свой рост в метрах: ")
            user_height = float(ask_height)
            break

        except ValueError:

            print(f"""{sep_big}
{sep_small} Неверный формат ввода!
{sep_big}""")            
user_height = round(user_height, 2)

# Расчёт ИМТ: вес / рост в квадрате
bmi = (user_weight * 100) / ((user_height ** 2) * 100)
bmi = round(bmi, 1)
# Расчёт воды: вес * 30 мл
water_needed = (user_weight * WATER_PER_KG) / 1000
water_needed = round(water_needed, 1)

# Вывод результата: Имя, Возраст, ИМТ, Норма воды.
print(sep_big)
print(f"{sep_small} Вот Ваш результат, {user_name}!")
print(sep_big)
print(f"{sep_small} Ваш возраст -------------------- {user_age}")
print(f"{sep_small} Ваш Индекс Массы Тела ---------- {bmi}")
print(f"{sep_small} Норма потребление воды в день -- {water_needed} л")
print(sep_big)
print(f"{sep_small} Не забывайте думать о себе! Приятного дня.")
print(sep_big)
