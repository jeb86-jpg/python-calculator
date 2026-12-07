def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Я запрещаю делить на ноль")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("Список чисел пустоват")
    return sum(numbers) / len(numbers)