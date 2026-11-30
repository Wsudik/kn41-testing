# Звіт до роботи
## Тема: Тестування з бібліотекою pytest
### Мета роботи: навчитися писати тести у вигляді функцій `pytest`, використовувати `assert`, `pytest.raises`, параметризацію, fixtures (зокрема `scope`, `conftest.py`, `tmp_path`, `capsys`, `monkeypatch`) і маркери.

---
### Виконання роботи

**Файли роботи:**
- [`app.py`](./app.py) — клас `Figure`;
- [`conftest.py`](./conftest.py) — спільні fixtures (`length`, `square`, `allowed_figures` зі `scope="module"`);
- [`test_app.py`](./test_app.py) — тести pytest;
- [`../pyproject.toml`](../pyproject.toml) — залежності Poetry та налаштування pytest (маркери `unit`, `slow`, `integration`).

**Встановлення pytest:**
```bash
poetry add --group dev pytest
# або
pip install pytest
```

**Команди запуску:**
```bash
cd lab07_2_pytest
poetry run pytest -v
poetry run pytest test_app.py::test_triangle_type -v
poetry run pytest -m unit -v
poetry run pytest --collect-only
poetry run pytest -x --tb=short
```

#### 1. Результат запуску з `-v`
```text
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0 -- .venv/bin/python
cachedir: .pytest_cache
rootdir: kn41_testing
configfile: pyproject.toml
collecting ... collected 22 items

test_app.py::test_triangle_type PASSED                                   [  4%]
test_app.py::test_invalid_length PASSED                                  [  9%]
test_app.py::test_allowed_figure[квадрат] PASSED                         [ 13%]
test_app.py::test_allowed_figure[прямокутник] PASSED                     [ 18%]
test_app.py::test_allowed_figure[трикутник] PASSED                       [ 22%]
test_app.py::test_angles[квадрат-4] PASSED                               [ 27%]
test_app.py::test_angles[прямокутник-4] PASSED                           [ 31%]
test_app.py::test_angles[трикутник-3] PASSED                             [ 36%]
test_app.py::test_square_length PASSED                                   [ 40%]
test_app.py::test_square_type_and_angles PASSED                          [ 45%]
test_app.py::test_allowed_figures_count PASSED                           [ 50%]
test_app.py::test_allowed_figures_contains_square PASSED                 [ 54%]
test_app.py::test_invalid_type[коло] PASSED                              [ 59%]
test_app.py::test_invalid_type[] PASSED                                  [ 63%]
test_app.py::test_invalid_type[Квадрат] PASSED                           [ 68%]
test_app.py::test_invalid_type[овал] PASSED                              [ 72%]
test_app.py::test_invalid_length_values[0] PASSED                        [ 77%]
test_app.py::test_invalid_length_values[-1] PASSED                       [ 81%]
test_app.py::test_invalid_length_values[-100] PASSED                     [ 86%]
test_app.py::test_save_to_file PASSED                                    [ 90%]
test_app.py::test_describe_output PASSED                                 [ 95%]
test_app.py::test_describe_custom_unit PASSED                            [100%]

============================== 22 passed in 0.03s ==============================
```

#### 2. Параметризація
Один тест виконується для всіх дозволених фігур (:star:), а також для кожного неправильного типу й кожної неправильної довжини (:fire:):
```python
@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.mark.parametrize("bad_type", ["коло", "", "Квадрат", "овал"])
def test_invalid_type(bad_type):
    with pytest.raises(AssertionError, match="Невідомий тип"):
        Figure(bad_type, 1)


@pytest.mark.parametrize("bad_length", [0, -1, -100])
def test_invalid_length_values(bad_length):
    with pytest.raises(AssertionError, match="більшою за 0"):
        Figure("квадрат", bad_length)
```

#### 3. Fixtures
У `conftest.py` fixture `square` залежить від fixture `length` і повертає квадрат із довжиною 10 (:star:). Pytest сам знаходить `conftest.py`, тож імпортувати fixtures у тести не потрібно:
```python
@pytest.fixture
def length():
    return 10


@pytest.fixture
def square(length):
    return Figure("квадрат", length)


def test_square_length(square):
    assert square.get_figure_length == 10
```
Fixture зі `scope="module"` (:star:) використовується у двох тестах, але створюється лише один раз (видно з виводу при запуску з `-s`):
```text
test_app.py::test_allowed_figures_count
[fixture allowed_figures створена один раз для модуля]
PASSED
test_app.py::test_allowed_figures_contains_square PASSED
```
Також використано вбудовані fixtures:
- `tmp_path` + `yield` — fixture `saved_file` записує фігуру у тимчасовий файл, а після тесту видаляє його;
- `capsys` — перевірка виводу методу `describe()` у консоль;
- `monkeypatch` — тимчасова зміна змінної середовища `FIGURE_UNIT` на `мм`.

#### 4. Маркери
Маркер `unit` додано до двох тестів (:star:), а сам маркер зареєстровано в `pyproject.toml`:
```toml
[tool.pytest.ini_options]
markers = [
    "unit: швидкі юніт-тести",
    "slow: повільні тести",
    "integration: інтеграційні тести",
]
```
Запуск лише цих тестів — `pytest -m unit -v`:
```text
collecting ... collected 22 items / 20 deselected / 2 selected

test_app.py::test_triangle_type PASSED                                   [ 50%]
test_app.py::test_invalid_length PASSED                                  [100%]

======================= 2 passed, 20 deselected in 0.03s =======================
```

#### 5. Навмисно зламаний тест і `pytest -x --tb=short` (:fire:)
У тесті `test_square_length` очікуване значення змінили з `10` на `5`:
```text
collected 22 items

test_app.py ........F

=================================== FAILURES ===================================
______________________________ test_square_length ______________________________
test_app.py:33: in test_square_length
    assert square.get_figure_length == 5
E   assert 10 == 5
E    +  where 10 = <app.Figure object at 0x7fc4517ed950>.get_figure_length
=========================== short test summary info ============================
FAILED test_app.py::test_square_length - assert 10 == 5
!!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
========================= 1 failed, 8 passed in 0.05s ==========================
```
**Пояснення:** `-x` зупинив запуск одразу після першої помилки, тому виконано лише 9 тестів із 22 (8 пройшли, 1 впав). `--tb=short` показав скорочений traceback: лише рядок тесту та значення, які порівнювались (`10 == 5`). Pytest сам розкрив, звідки взялось `10` (`square.get_figure_length`), хоча ми написали звичайний `assert`. Після повернення очікуваного значення `10` усі тести знову проходять.

#### 6. Різниця між `unittest.TestCase` і функцією `pytest`
| `unittest.TestCase` | `pytest` |
|---|---|
| тест — метод класу, що наслідує `TestCase` | тест — звичайна функція `test_...` |
| перевірки через `self.assertEqual`, `self.assertRaises` тощо | звичайний `assert` і `pytest.raises` |
| підготовка через `setUp`/`tearDown` | fixtures, які тест запитує аргументом |
| кілька наборів даних через `subTest` | `@pytest.mark.parametrize` (кожен набір — окремий тест) |
| вбудована бібліотека Python | стороння бібліотека, але вміє запускати і тести `unittest` |

---
### Висновок:
- **Що зроблено:** написано 22 тести pytest із параметризацією, fixtures (`conftest.py`, `scope="module"`, `yield`, `tmp_path`, `capsys`, `monkeypatch`) та маркером `unit`; налаштовано pytest у `pyproject.toml`.
- **Чи досягнуто мети:** так, усі тести проходять.
- **Нові знання:** fixtures і їхня область дії, параметризація, маркери, корисні ключі `--collect-only`, `-x`, `--tb=short`.
- **Чи вдалось відповісти на всі запитання:** так.
- **Чи вдалося виконати всі завдання:** так, включно із завданнями зі :star: та :fire:.
- **Складності:** pytest за замовчуванням екранує кирилицю в назвах параметризованих тестів; для читабельного виводу додано відповідну опцію в `pyproject.toml`.
- **Feedback:** формат зручний.
- **Suggestions:** більше прикладів із `conftest.py` для кількох папок.
