import pytest

from app import Figure


@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("трикутник", 4)
    assert triangle.type == "трикутник"


@pytest.mark.unit
def test_invalid_length():
    with pytest.raises(AssertionError):
        Figure("квадрат", 0)


@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.mark.parametrize(
    ("figure_type", "angles"),
    [("квадрат", 4), ("прямокутник", 4), ("трикутник", 3)],
)
def test_angles(figure_type, angles):
    assert Figure(figure_type, 1).get_angles == angles


# --- fixtures -------------------------------------------------------------
def test_square_length(square):
    assert square.get_figure_length == 10


def test_square_type_and_angles(square):
    assert square.type == "квадрат"
    assert square.get_angles == 4


def test_allowed_figures_count(allowed_figures):
    assert len(allowed_figures) == 3


def test_allowed_figures_contains_square(allowed_figures):
    assert "квадрат" in allowed_figures


# --- неправильні дані -----------------------------------------------------
@pytest.mark.parametrize("bad_type", ["коло", "", "Квадрат", "овал"])
def test_invalid_type(bad_type):
    with pytest.raises(AssertionError, match="Невідомий тип"):
        Figure(bad_type, 1)


@pytest.mark.parametrize("bad_length", [0, -1, -100])
def test_invalid_length_values(bad_length):
    with pytest.raises(AssertionError, match="більшою за 0"):
        Figure("квадрат", bad_length)


# --- вбудовані fixtures ---------------------------------------------------
@pytest.fixture
def saved_file(tmp_path, square):
    path = tmp_path / "figure.txt"
    square.save(path)
    yield path
    path.unlink()


def test_save_to_file(saved_file):
    assert saved_file.read_text(encoding="utf-8") == "квадрат;10"


def test_describe_output(capsys, square):
    square.describe()
    assert capsys.readouterr().out == "квадрат: 10 см\n"


def test_describe_custom_unit(capsys, monkeypatch, square):
    monkeypatch.setenv("FIGURE_UNIT", "мм")
    square.describe()
    assert capsys.readouterr().out == "квадрат: 10 мм\n"
