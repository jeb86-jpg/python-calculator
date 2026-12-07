import unittest
import io
from unittest.mock import patch
from main import add, subtract, multiply, divide, average, print_help


class TestCalculator(unittest.TestCase):
    """Тесты для арифметических функций из main.py."""

    # ---------- Корректные данные ----------

    def test_add(self):
        """add должна корректно складывать числа."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)

    def test_subtract(self):
        """subtract должна корректно вычитать числа."""
        self.assertEqual(subtract(10, 4), 6)
        self.assertEqual(subtract(-5, -5), 0)
        self.assertEqual(subtract(0, 7), -7)

    def test_multiply(self):
        """multiply должна корректно умножать числа."""
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 5), -10)
        self.assertEqual(multiply(0, 100), 0)

    def test_divide(self):
        """divide должна корректно делить числа."""
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(-9, 3), -3)
        self.assertAlmostEqual(divide(1, 3), 1 / 3)

    def test_average(self):
        """average должна возвращать среднее арифметическое списка."""
        self.assertEqual(average([1, 2, 3, 4, 5]), 3)
        self.assertEqual(average([10]), 10)
        self.assertAlmostEqual(average([1, 2]), 1.5)

    # ---------- Ошибочные / граничные сценарии ----------

    def test_divide_by_zero(self):
        """divide при b == 0 должна вызывать ValueError с нужным сообщением."""
        with self.assertRaises(ValueError) as ctx:
            divide(5, 0)
        # Исправлено под актуальный main.py
        self.assertEqual(str(ctx.exception), "Ошибка: На ноль делить не получиться")

    def test_average_empty_list(self):
        """average при пустом списке должна вызывать ValueError с нужным сообщением."""
        with self.assertRaises(ValueError) as ctx:
            average([])
        # Исправлено под актуальный main.py
        self.assertEqual(str(ctx.exception), "Список чисел пустоват")

    # ---------- Тест для новой функции ----------

    @patch('sys.stdout', new_callable=io.StringIO)
    def test_print_help(self, mock_stdout):
        """print_help должна выводить текст справки без ошибок."""
        print_help()
        output = mock_stdout.getvalue()
        # Проверяем, что в выводе есть ключевая фраза
        self.assertIn("СПРАВКА", output)


if __name__ == "__main__":
    unittest.main()