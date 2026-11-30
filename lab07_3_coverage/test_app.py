import pytest

from app import Figure, main


@pytest.mark.parametrize(
    ("figure_type", "expected_angles"),
    [("квадрат", 4), ("прямокутник", 4), ("трикутник", 3)],
)
def test_get_angles(figure_type, expected_angles):
    assert Figure(figure_type, 1).get_angles == expected_angles


@pytest.mark.parametrize(
    ("figure_type", "expected"),
    [("квадрат", 8), ("прямокутник", 8), ("трикутник", 6)],
)
def test_perimeter(figure_type, expected):
    assert Figure(figure_type, 2).perimeter == expected


def test_invalid_length():
    with pytest.raises(AssertionError):
        Figure("квадрат", 0)


def test_invalid_type():
    with pytest.raises(AssertionError):
        Figure("коло", 1)


def test_unknown_type_uses_fallback():
    figure = Figure("квадрат", 1)
    figure.type = "коло"
    assert figure.get_angles == 0


def test_main_output(capsys):
    main()
    assert capsys.readouterr().out.splitlines() == [
        "квадрат 4 8",
        "прямокутник 4 8",
        "трикутник 3 6",
    ]
