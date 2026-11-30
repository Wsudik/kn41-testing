import unittest
from unittest.mock import patch

from app import (
    Figure,
    ask_number,
    count_symbols,
    count_vowels,
    create_name,
    divide,
    validate_number,
)


class TestValidation(unittest.TestCase):
    def test_valid_number(self):
        self.assertEqual(5.0, validate_number("5"))
        self.assertEqual(2.5, validate_number(2.5))

    def test_not_a_number(self):
        with self.assertRaises(ValueError):
            validate_number("abc")

    def test_negative_and_zero(self):
        for value in ["-3", "0"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_number(value)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            create_name("")
        self.assertEqual("Оля", create_name("Оля"))


class TestTextFunctions(unittest.TestCase):
    def test_count_symbols(self):
        self.assertEqual(3, count_symbols("abc"))
        self.assertEqual(0, count_symbols(""))

    def test_divide(self):
        self.assertEqual(2, divide(10, 5))

    def test_divide_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(1, 0)

    def test_vowels_english(self):
        self.assertEqual(2, count_vowels("hello"))

    def test_vowels_ukrainian(self):
        self.assertEqual(3, count_vowels("їжачок"))
        self.assertEqual(4, count_vowels("Україна"))

    def test_vowels_empty(self):
        self.assertEqual(0, count_vowels(""))

    def test_vowels_digits(self):
        self.assertEqual(0, count_vowels("12345"))
        self.assertEqual(1, count_vowels("1a2"))


class TestFigure(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.allowed = list(Figure.FIGURES)

    def setUp(self) -> None:
        self.obj = Figure("квадрат", 5)

    def tearDown(self) -> None:
        del self.obj

    def test_figure_type(self):
        self.assertEqual("квадрат", self.obj.get_figure_type)

    def test_figure_length(self):
        self.assertEqual(5, self.obj.get_figure_length)

    def test_angles(self):
        expected = {"квадрат": 4, "прямокутник": 4, "трикутник": 3}
        for figure_type, angles in expected.items():
            with self.subTest(figure=figure_type):
                self.assertEqual(angles, Figure(figure_type, 1).get_angles)

    def test_all_figure_types(self):
        for figure_type in self.allowed:
            with self.subTest(figure=figure_type):
                self.assertEqual(figure_type, Figure(figure_type, 2).get_figure_type)

    def test_zero_length(self):
        with self.assertRaises(AssertionError):
            Figure("квадрат", 0)

    def test_negative_length(self):
        with self.assertRaises(AssertionError):
            Figure("трикутник", -4)

    def test_unknown_figure(self):
        with self.assertRaises(AssertionError):
            Figure("коло", 1)


class TestInput(unittest.TestCase):
    @patch("builtins.input", return_value="5")
    def test_ask_number(self, mock_input):
        self.assertEqual(5.0, ask_number())
        mock_input.assert_called_once()

    @patch("builtins.input", return_value="-1")
    def test_ask_number_invalid(self, mock_input):
        with self.assertRaises(ValueError):
            ask_number()


if __name__ == "__main__":
    unittest.main(verbosity=2)
