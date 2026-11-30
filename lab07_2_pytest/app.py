"""Робота 07.2: тестування з бібліотекою pytest."""
import os


class Figure:
    FIGURES = ["квадрат", "прямокутник", "трикутник"]

    def __init__(self, figure_type: str, length: int) -> None:
        assert length > 0, "Довжина має бути більшою за 0!"
        assert figure_type in self.FIGURES, "Невідомий тип фігури"
        self.type = figure_type
        self.length = length

    @property
    def get_figure_length(self) -> int:
        return self.length

    @property
    def get_angles(self) -> int:
        if self.type in ["квадрат", "прямокутник"]:
            return 4
        return 3

    def describe(self) -> None:
        unit = os.environ.get("FIGURE_UNIT", "см")
        print(f"{self.type}: {self.length} {unit}")

    def save(self, path) -> None:
        path.write_text(f"{self.type};{self.length}", encoding="utf-8")
