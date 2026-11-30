"""Робота 07.1: загальне тестування та юніт-тести."""

VOWELS = "аеєиіїоуюяaeiouy"


def validate_number(value) -> float:
    """Перетворює введене значення на додатне число або повідомляє про помилку."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"'{value}' не є числом") from None
    if number <= 0:
        raise ValueError("Число має бути більшим за нуль")
    return number


def create_name(name: str) -> str:
    if not name:
        raise ValueError("Ім'я не може бути порожнім")
    return name


def count_symbols(text: str) -> int:
    return len(text)


def divide(a: float, b: float) -> float:
    return a / b


def count_vowels(text: str) -> int:
    """Рахує кількість голосних (українських та англійських) у рядку."""
    return sum(1 for char in text.lower() if char in VOWELS)


def ask_number() -> float:
    """Запитує число у користувача та перевіряє його."""
    value = input("Введіть додатне число: ")
    return validate_number(value)


class Figure:
    FIGURES = ["квадрат", "прямокутник", "трикутник"]

    def __init__(self, figure_type: str, length: int) -> None:
        assert length > 0, "Довжина має бути більшою за 0!"
        assert figure_type in self.FIGURES, "Невідомий тип фігури"
        self.type = figure_type
        self.length = length

    @property
    def get_figure_type(self) -> str:
        return self.type

    @property
    def get_figure_length(self) -> int:
        return self.length

    @property
    def get_angles(self) -> int:
        if self.type in ["квадрат", "прямокутник"]:
            return 4
        if self.type == "трикутник":
            return 3
        return 0


if __name__ == "__main__":  # pragma: no cover
    for raw in ["5", "-3", "abc"]:
        try:
            print(f"{raw!r} -> {validate_number(raw)}")
        except ValueError as error:
            print(f"{raw!r} -> ValueError: {error}")
    for figure in [Figure("квадрат", 5), Figure("трикутник", 3)]:
        print(figure.get_figure_type, figure.get_figure_length, figure.get_angles)
