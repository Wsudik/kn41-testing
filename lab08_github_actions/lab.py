"""Програма з попередніх робіт, яку запускає GitHub Actions."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lab07_3_coverage"))

from app import Figure  # noqa: E402


def main() -> None:
    print(f"Python {sys.version.split()[0]}")
    for figure_type in Figure.FIGURES:
        figure = Figure(figure_type, 3)
        print(f"{figure_type:<12} кутів: {figure.get_angles}  периметр: {figure.perimeter}")


if __name__ == "__main__":
    main()
