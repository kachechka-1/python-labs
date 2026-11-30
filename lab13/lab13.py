# Лабораторна робота № 13. Функції, які повертають результат. Варіант № 4


def is_even(number):
    """
    Приймає ціле число і повертає True, якщо воно парне, і False, якщо непарне.
    """
    return number % 2 == 0


def rectangle_area(width, height):
    """
    Приймає ширину і висоту прямокутника та повертає його площу.
    """
    return width * height


def power(base, exponent):
    """
    Приймає основу base і показник степеня exponent та повертає base у степені exponent.
    """
    return base ** exponent


def count_words(sentence):
    """
    Приймає речення і повертає кількість слів у ньому (слова розділені пробілами).
    """
    words = sentence.split()
    return len(words)


def get_wind_type(speed):
    """
    Приймає швидкість вітру в м/с і повертає його тип.
    Межі без проміжків: < 1 — штиль, 1..<5 — слабкий, 5..<9 — помірний,
    9..<19 — сильний, від 19 — ураган.
    """
    if speed < 1:
        return "штиль"
    elif speed < 5:
        return "слабкий"
    elif speed < 9:
        return "помірний"
    elif speed < 19:
        return "сильний"
    else:
        return "ураган"


if __name__ == "__main__":
    print("--- Завдання 1: Перевірка на парність ---")
    try:
        number = int(input("Введіть ціле число: "))
        if is_even(number):
            print(f"Число {number} є парним.")
        else:
            print(f"Число {number} є непарним.")
    except ValueError:
        print("Некоректне введення. Потрібно ввести ціле число.")

    print("\n--- Завдання 2: Площа прямокутника ---")
    try:
        width = float(input("Введіть ширину прямокутника: ").replace(",", "."))
        height = float(input("Введіть висоту прямокутника: ").replace(",", "."))
        area = rectangle_area(width, height)
        print(f"Площа прямокутника з шириною {width} і висотою {height} дорівнює {area}.")
    except ValueError:
        print("Некоректне введення. Потрібно ввести числа.")

    print("\n--- Завдання 3: Піднесення до степеня ---")
    print(f"2 у степені 3 = {power(2, 3)}")
    print(f"5 у степені 0 = {power(5, 0)}")
    print(f"10 у степені 2 = {power(10, 2)}")
    print(f"9 у степені 0.5 = {power(9, 0.5)}")
    print(f"2 у степені -1 = {power(2, -1)}")

    print("\n--- Завдання 4: Кількість слів ---")
    sentence = input("Введіть речення: ")
    print(f"У введеному реченні {count_words(sentence)} слів.")

    print("\n--- Завдання 5: Характер вітру ---")
    try:
        wind_speed = float(input("Введіть швидкість вітру в м/с: ").replace(",", "."))
        print(f"При швидкості {wind_speed} м/с вітер: {get_wind_type(wind_speed)}.")
    except ValueError:
        print("Некоректне введення. Потрібно ввести число.")
    # перевірка всіх меж
    for test_speed in (0.5, 3, 4.5, 5, 8, 9, 10, 18, 19, 25):
        print(f"{test_speed} м/с: {get_wind_type(test_speed)}")
