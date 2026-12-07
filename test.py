import unittest
from main import add, subtract, multiply, divide, average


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
        self.assertEqual(str(ctx.exception), "Деление на ноль невозможно")

    def test_average_empty_list(self):
        """average при пустом списке должна вызывать ValueError с нужным сообщением."""
        with self.assertRaises(ValueError) as ctx:
            average([])
        self.assertEqual(str(ctx.exception), "Список чисел пуст")


if __name__ == "__main__":
    unittest.main()