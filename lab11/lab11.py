# Лабораторна робота № 11. Цикли while і табулювання функцій. Варіант № 4
import math
import time

# ============ Частина 1. Табулювання функції y = x^3 * ln(1 + x) ============
# Обчислити кількість і добуток значень y < 100 (інтервал [1; 6])
start_x = float(input("Введіть початкове значення інтервалу a: "))
end_x = float(input("Введіть кінцеве значення інтервалу b: "))
step = float(input("Введіть крок h: "))

# крок має бути додатним, інакше x ніколи не дійде до кінця інтервалу і цикл не закінчиться
if step <= 0:
    print("Крок h має бути додатним числом.")
else:
    count_condition = 0
    product_condition = 1.0     # добуток починаємо з 1, бо 0 * будь-що = 0
    x_value = start_x

    print("\n--- Табулювання функції y = x^3 * ln(1 + x) ---")
    print("-----------------------------------")
    print("|   x   |          y          |")
    print("-----------------------------------")

    # 1e-9 — крихітний допуск на похибку дробових чисел: останню точку не губимо,
    # а точок за межами інтервалу не додаємо
    while x_value <= end_x + 1e-9:
        y_value = x_value ** 3 * math.log(1 + x_value)
        print(f"| {x_value:^5.2f} | {y_value:^17.4f} |")
        if y_value < 100:
            count_condition += 1
            product_condition *= y_value
        x_value += step

    print("-----------------------------------")
    print("\n--- Результати умовного обчислення ---")
    print("Умова: y < 100")
    print(f"Кількість значень, що відповідають умові: {count_condition}")
    print(f"Добуток цих значень y: {product_condition:.4f}")
    print("--------------------------------------")

# ============ Частина 2. Практичне заняття 7: цикл while ============

# Завдання 1. Непарні числа від 0 до 10
number = 0
odd_numbers = []
while number <= 10:
    if number % 2 != 0:
        odd_numbers.append(number)
    number += 1
print("\nНепарні числа від 0 до 10:", odd_numbers)

# Завдання 2. Парні числа від 0 до 20
number = 0
even_numbers = []
while number <= 20:
    even_numbers.append(number)
    number += 2
print("Парні числа від 0 до 20:", even_numbers)

# Завдання 3. Сума введених чисел, 0 — кінець введення
total = 0.0
while True:
    entered_number = float(input("Введіть число (0 — кінець): "))
    if entered_number == 0:
        break
    total += entered_number
print(f"Сума введених чисел: {total}")

# Завдання 4. Зворотний відлік секунд
seconds_left = int(input("Введіть кількість секунд: "))
while seconds_left > 0:
    print(f"Залишилось {seconds_left} секунд")
    time.sleep(1)
    seconds_left -= 1
print("Час вийшов!")

# Завдання 5. y = a*x^3 + a^2*(x^3 - b) на [x0; xk] з кроком dx (варіант 4)
x_start = 5.3
x_end = 10.3
x_step = 0.25
param_a = 1.35
param_b = -6.25

print("\nТабулювання функції y = a*x^3 + a^2*(x^3 - b):")
print("+--------+-------------------+")
print("|   x    |         y         |")
print("+--------+-------------------+")
x_value = x_start
while x_value <= x_end + 1e-9:
    y_value = param_a * x_value ** 3 + param_a ** 2 * (x_value ** 3 - param_b)
    print(f"| {x_value:6.2f} | {y_value:17.4f} |")
    x_value += x_step
print("+--------+-------------------+")
