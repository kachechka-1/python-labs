# Лабораторна робота № 12. Списки (одновимірні масиви). Варіант № 4
# Обчислити різницю між сумами елементів з непарними і парними номерами.

numbers = []    # список для введеного масиву

count_text = input("Введіть кількість елементів масиву: ")
if not count_text.strip().isdigit() or int(count_text) == 0:
    print("Кількість елементів має бути цілим додатним числом.")
else:
    count = int(count_text)

    # Введення елементів масиву (можна з комою: 0,1 або з крапкою: 0.1)
    print(f"Введіть {count} чисел:")
    for index in range(count):
        element = float(input(f"Введіть елемент {index + 1}: ").replace(",", "."))
        numbers.append(element)

    print("-" * 40)
    print("Введено масив:", " ".join(f"{value:g}" for value in numbers))
    print("-" * 40)

    # Суми елементів з непарними (1-й, 3-й, ...) і парними (2-й, 4-й, ...) номерами
    sum_odd_positions = 0.0
    sum_even_positions = 0.0
    for position, value in enumerate(numbers, start=1):
        if position % 2 == 1:
            sum_odd_positions += value
        else:
            sum_even_positions += value

    difference = sum_odd_positions - sum_even_positions

    print(f"Сума елементів з непарними номерами: {sum_odd_positions:.2f}")
    print(f"Сума елементів з парними номерами: {sum_even_positions:.2f}")
    print(f"Різниця між ними: {difference:.2f}")
    print("-" * 40)
