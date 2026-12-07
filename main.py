def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Ошибка: На ноль делить не получиться")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("Список чисел пустоват")
    return sum(numbers) / len(numbers)


def print_help():
    """Выводит справку по использованию программы."""
    print("=== СПРАВКА ===")
    print("Это учебный калькулятор.")
    print("Доступные функции:")
    print("- add(a, b) - сложение")
    print("- subtract(a, b) - вычитание")
    print("- multiply(a, b) - умножение")
    print("- divide(a, b) - деление")
    print("- average(numbers) - среднее арифметическое списка чисел")
    print("===============")


def print_welcome():
    """Выводит приветствие с краткой инструкцией."""
    print("Добро пожаловать в Учебный калькулятор!")
    print("Для получения списка команд введите print_help()")