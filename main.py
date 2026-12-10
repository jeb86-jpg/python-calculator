def add(a, b):
    """Возвращает сумму двух чисел."""
    return a + b

def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b

def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b

def divide(a, b):
    """Возвращает частное двух чисел. Вызывает ошибку при делении на ноль."""
    if b == 0:
        raise ZeroDivisionError("Деление на ноль невозможно!")
    return a / b

def main():
    print("=== Калькулятор ===")
    print("Введите выражение в формате: число операция число (например, 5 + 3)")
    print("Для выхода введите 'q' или 'exit'.")
    print("-------------------")

    while True:
        user_input = input("Введите выражение: ").strip().lower()
        
        # Проверка на выход
        if user_input in ['q', 'exit', 'выход']:
            print("До свидания!")
            break
            
        try:
            # Разбиваем ввод на части (число, знак, число)
            parts = user_input.split()
            if len(parts) != 3:
                print("Ошибка: Введите ровно три элемента через пробел (например, 10 / 2).")
                continue
                
            num1 = float(parts[0])
            operator = parts[1]
            num2 = float(parts[2])
            
            # Выполнение операции
            if operator == '+':
                result = add(num1, num2)
            elif operator == '-':
                result = subtract(num1, num2)
            elif operator == '*':
                result = multiply(num1, num2)
            elif operator == '/':
                result = divide(num1, num2)
            else:
                print("Ошибка: Неизвестная операция. Используйте +, -, * или /.")
                continue
            
            # Красивый вывод результата (убираем .0 у целых чисел)
            if result.is_integer():
                print(f"Результат: {int(result)}")
            else:
                print(f"Результат: {result}")
                
        except ValueError:
            print("Ошибка: Введите числа корректно (используйте цифры).")
        except ZeroDivisionError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Произошла непредвиденная ошибка: {e}")

if __name__ == "__main__":
    main()