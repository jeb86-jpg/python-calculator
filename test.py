import unittest
from main import add, subtract, multiply, divide

class TestCalculator(unittest.TestCase):
    """Класс для тестирования функций калькулятора."""

    def test_add(self):
        """Тестирование функции сложения."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(10.5, 2.5), 13.0)

    def test_subtract(self):
        """Тестирование функции вычитания."""
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(5, 5), 0)
        self.assertEqual(subtract(-3, -2), -1)

    def test_multiply(self):
        """Тестирование функции умножения."""
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 3), -6)
        self.assertEqual(multiply(0, 5), 0)

    def test_divide(self):
        """Тестирование функции деления."""
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(5, 2), 2.5)
        self.assertEqual(divide(-10, 2), -5)

    def test_divide_by_zero(self):
        """Тестирование обработки ошибки при делении на ноль."""
        # Проверяем, что при делении на ноль вызывается исключение ZeroDivisionError
        with self.assertRaises(ZeroDivisionError):
            divide(5, 0)

if __name__ == '__main__':
    unittest.main()