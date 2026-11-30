# Звіт до роботи
## Тема: Покриття коду (Coverage)
### Мета роботи: навчитися вимірювати покриття рядків і розгалужень за допомогою `coverage.py` та `pytest-cov`, читати звіт, налаштовувати `.coveragerc`, формувати HTML/XML-звіти й розуміти, чого покриття не доводить.

---
### Виконання роботи

**Файли роботи:**
- [`app.py`](./app.py) — клас `Figure` (властивості `get_angles`, `perimeter` з розгалуженнями) і функція `main`;
- [`test_app.py`](./test_app.py) — повний набір pytest-тестів;
- [`test_unittest.py`](./test_unittest.py) — unittest-тести;
- [`check_triangle_only.py`](./check_triangle_only.py) — початковий набір (лише трикутник), для порівняння «до/після»;
- [`check_no_assert.py`](./check_no_assert.py) — тест без перевірок, для демонстрації межі coverage;
- [`.coveragerc`](./.coveragerc) — налаштування coverage.

Результати нижче взято з автоматичного запуску в GitHub Actions (job `07.3 coverage` у workflow [`tests.yml`](../.github/workflows/tests.yml)): [запуск №1](https://github.com/Wsudik/kn41-testing/actions/runs/46507255003).

**Встановлення та команди:**
```bash
poetry add --group dev coverage pytest pytest-cov
cd lab07_3_coverage

poetry run coverage erase
poetry run coverage run -m pytest -v
poetry run coverage report -m

poetry run pytest --cov=app --cov-branch --cov-report=term-missing -v
poetry run coverage html     # htmlcov/index.html
poetry run coverage xml      # coverage.xml
```

#### 1. Покриття ДО доповнення тестів (лише трикутник)
```text
$ coverage run -m pytest check_triangle_only.py -q
1 passed in 0.02s
$ coverage report -m
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      23      8      8      2    55%   16, 19, 23-25, 29-31
----------------------------------------------------
TOTAL       23      8      8      2    55%
```
**Які рядки були пропущені і чому:**
- `16` — `return 4`: квадрат і прямокутник не тестувались, тому гілка `if self.type in ["квадрат", "прямокутник"]` ніколи не була істинною;
- `19` — `return 0`: запасна гілка для невідомого типу;
- `23-25` — властивість `perimeter` взагалі не викликалась;
- `29-31` — функція `main` не викликалась;
- `BrPart = 2` — дві умови виконались лише в одному напрямку.

#### 2. Окремий запуск unittest
```text
$ coverage run -m unittest discover -p "test_unittest.py" -v
test_invalid_length_raises_assertion_error ... ok
test_rectangle_has_four_angles ... ok
test_square_has_four_angles ... ok
test_triangle_has_three_angles ... ok
Ran 4 tests in 0.001s
OK
$ coverage report -m
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      23      7      8      1    61%   19, 23-25, 29-31
----------------------------------------------------
TOTAL       23      7      8      1    61%
```

#### 3. Покриття ПІСЛЯ доповнення тестів (pytest)
Додано тести для квадрата, прямокутника і трикутника (:star:), периметра, невідомого типу та функції `main`:
```text
$ coverage run -m pytest -v
collecting ... collected 14 items

test_app.py::test_get_angles[квадрат-4] PASSED                           [  7%]
test_app.py::test_get_angles[прямокутник-4] PASSED                       [ 14%]
test_app.py::test_get_angles[трикутник-3] PASSED                         [ 21%]
test_app.py::test_perimeter[квадрат-8] PASSED                            [ 28%]
test_app.py::test_perimeter[прямокутник-8] PASSED                        [ 35%]
test_app.py::test_perimeter[трикутник-6] PASSED                          [ 42%]
test_app.py::test_invalid_length PASSED                                  [ 50%]
test_app.py::test_invalid_type PASSED                                    [ 57%]
test_app.py::test_unknown_type_uses_fallback PASSED                      [ 64%]
test_app.py::test_main_output PASSED                                     [ 71%]
test_unittest.py::TestFigure::test_invalid_length_raises_assertion_error PASSED [ 78%]
test_unittest.py::TestFigure::test_rectangle_has_four_angles PASSED      [ 85%]
test_unittest.py::TestFigure::test_square_has_four_angles PASSED         [ 92%]
test_unittest.py::TestFigure::test_triangle_has_three_angles PASSED      [100%]

============================== 14 passed in 0.06s ==============================
$ coverage report -m
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      23      0      8      0   100%
----------------------------------------------------
TOTAL       23      0      8      0   100%
```

**Порівняння:**

| Набір тестів | Stmts | Miss | Branch | BrPart | Cover |
|---|---|---|---|---|---|
| лише трикутник (до) | 23 | 8 | 8 | 2 | 55% |
| unittest (4 тести) | 23 | 7 | 8 | 1 | 61% |
| pytest (після) | 23 | 0 | 8 | 0 | **100%** |

#### 4. Поріг покриття, HTML- та XML-звіти (:fire:)
```text
$ pytest --cov=app --cov-branch --cov-report=term-missing --cov-report=html --cov-report=xml --cov-fail-under=90
collected 14 items

test_app.py ..........                                                   [ 71%]
test_unittest.py ....                                                    [100%]

================================ tests coverage ================================
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      23      0      8      0   100%
----------------------------------------------------
TOTAL       23      0      8      0   100%
Coverage HTML written to dir htmlcov
Coverage XML written to file coverage.xml
Required test coverage of 90% reached. Total coverage: 100.00%
============================== 14 passed in 0.08s ==============================
```
Поріг 90% задано через `--cov-fail-under=90`. Якщо покриття буде нижчим, команда завершиться з помилкою, і job у GitHub Actions стане червоним (:fire: перевірка coverage у CI).

HTML- і XML-звіти зберігаються як артефакт `coverage-report` запуску в GitHub Actions, а не в репозиторії (`htmlcov/` і `coverage.xml` додано до `.gitignore`):
- **HTML** (`htmlcov/index.html`) — для людей: у браузері видно кожен рядок коду, підсвічений зеленим (виконаний) або червоним (пропущений);
- **XML** (`coverage.xml`, формат Cobertura) — для інструментів: CI-систем і сервісів на кшталт Codecov, які будують графіки та баджі.

#### 5. `.coveragerc` та межі вимірювання
```ini
[run]
source = .
branch = true

[report]
omit =
    test_*.py
    check_*.py
    */tests/*
    */__init__.py
    */.venv/*
show_missing = true
```
`source = .` охоплює `app.py`, а тестові файли (`test_*.py`, `check_*.py`) виключені через `omit`, тому у звіті лише `app.py` (:star:).

#### 6. `pragma: no cover`
Точку входу скрипта позначено:
```python
if __name__ == "__main__":  # pragma: no cover
    main()
```
Порівняння (той самий набір pytest-тестів):

| Варіант | Stmts | Miss | Branch | BrPart | Cover | Missing |
|---|---|---|---|---|---|---|
| з `pragma: no cover` | 23 | 0 | 8 | 0 | 100% | — |
| без `pragma: no cover` | 25 | 1 | 10 | 1 | 94% | 35 |

```text
# без pragma
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      25      1     10      1    94%   35
```
**Чому використали:** рядок `main()` під `if __name__ == "__main__":` виконується лише при запуску файла як скрипта і ніколи під час імпорту в тестах. Сама логіка `main()` при цьому **перевіряється** тестом `test_main_output`, тож виключення не приховує неперевірену поведінку: воно прибирає лише службовий рядок запуску (:fire:).

#### 7. Чого coverage не доводить
Тест без жодного `assert`:
```python
def test_angles_without_assert():
    for figure_type in Figure.FIGURES:
        Figure(figure_type, 1).get_angles
```
```text
Name     Stmts   Miss Branch BrPart  Cover   Missing
----------------------------------------------------
app.py      23      7      8      1    61%   19, 23-25, 29-31
```
Він дає **таке саме** покриття (61%), як і чотири справжні unittest-тести, хоча нічого не перевіряє: якби `get_angles` повертав неправильне число, тест усе одно пройшов би. Після додавання перевірки очікуваного значення (`assert Figure(...).get_angles == expected_angles` у `test_get_angles`) тест гарантує не лише те, що код виконався, а й те, що результат правильний.

**Line coverage vs branch coverage:**
- **line coverage** показує, чи виконався кожен рядок хоча б раз;
- **branch coverage** показує, чи пройшли тести обидва напрямки кожної умови (`if` істинний і хибний). Наприклад, рядок `if self.type == "трикутник":` може бути виконаний, але якщо умова завжди була істинною, гілка «хибно» залишиться неперевіреною (`BrPart`).

100% line coverage не означає відсутності помилок: покриття показує лише, *що код виконувався*, а не *що результат перевірено*; також воно не перевіряє дані, яких немає в тестах (граничні значення, неочікувані типи).

---
### Висновок:
- **Що зроблено:** виміряно покриття для початкового (55%) і доповненого (100%) наборів тестів, окремо для unittest (61%) і pytest; налаштовано `.coveragerc`, поріг 90%, HTML/XML-звіти та перевірку coverage у GitHub Actions; порівняно результат із `pragma: no cover` і без нього (100% / 94%).
- **Чи досягнуто мети:** так.
- **Нові знання:** різниця між line і branch coverage, стовпці `Stmts/Miss/Branch/BrPart`, налаштування `source`/`omit`, коректне використання `pragma: no cover`.
- **Чи вдалось відповісти на всі запитання:** так.
- **Чи вдалося виконати всі завдання:** так, включно із завданнями зі :star: та :fire:.
- **Складності:** щоб порівнювати набори тестів, перед кожним вимірюванням потрібно виконувати `coverage erase`, інакше дані накопичуються.
- **Feedback:** формат зручний.
- **Suggestions:** —
