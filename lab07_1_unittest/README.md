# Звіт до роботи
## Тема: Загальне тестування та юніт-тести (unittest)
### Мета роботи: навчитися перевіряти дані за допомогою `assert` і винятків, писати юніт-тести з `unittest.TestCase`, використовувати `subTest` та `unittest.mock`.

---
### Виконання роботи

**Файли роботи:**
- [`app.py`](./app.py) — функції, що тестуються, та клас `Figure`;
- [`test_app.py`](./test_app.py) — юніт-тести (`unittest`).

**Команди запуску:**
```bash
cd lab07_1_unittest
python app.py               # ручна перевірка
python test_app.py          # запуск тестів через unittest.main()
python -m unittest -v       # автоматичний пошук тестів
```

#### 1. Перевірка даних
Створили власну перевірку числа `validate_number`: вона перетворює значення на `float` і викликає `ValueError`, якщо введено не число або число ≤ 0. Також використали `create_name` з `raise ValueError` для порожнього імені, а в класі `Figure` перевірки через `assert`.

Результат ручної перевірки (`python app.py`):
```text
'5' -> 5.0
'-3' -> ValueError: Число має бути більшим за нуль
'abc' -> ValueError: 'abc' не є числом
квадрат 5 4
трикутник 3 3
```
- правильне введення (`"5"`) повертає число `5.0`;
- неправильне введення (`"-3"`, `"abc"`) зупиняє виконання з `ValueError` і зрозумілим повідомленням.

`assert` доречний для внутрішніх перевірок програми (інваріантів), а `raise ValueError` — коли треба повідомити, що функції передали неправильний аргумент.

#### 2. Тестування функцій
- `count_symbols` — перевірено звичайний і порожній рядок;
- `divide` — перевірено звичайне ділення та виняток `ZeroDivisionError`;
- `count_vowels` (рахує голосні) — 4 тести: англійський текст, українські літери, порожній рядок, рядок із цифрами.

#### 3. Клас `Figure`
Створили кілька об'єктів `Figure` і перевірили `get_figure_type`, `get_figure_length` вручну та тестами. Додали властивість `get_angles` і тести для квадрата, прямокутника та трикутника, а також тести для нульової довжини, від'ємної довжини та невідомого типу фігури (`AssertionError`).

Використано життєвий цикл тесту:
- `setUpClass` — один раз зберігає список дозволених фігур;
- `setUp` — перед кожним тестом створює `Figure("квадрат", 5)`;
- `tearDown` — після кожного тесту видаляє об'єкт.

#### 4. Тест, який спочатку не проходив
Перша версія `count_vowels` порівнювала символи без урахування регістру:
```python
return sum(1 for char in text if char in VOWELS)
```
Тест для слова `"Україна"` очікував 4 голосні, а отримав 3, бо велика літера `У` не входить до рядка `VOWELS`:
```text
test_vowels_ukrainian (test_app.TestTextFunctions.test_vowels_ukrainian) ... FAIL

======================================================================
FAIL: test_vowels_ukrainian (test_app.TestTextFunctions.test_vowels_ukrainian)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "lab07_1_unittest/test_app.py", line 53, in test_vowels_ukrainian
    self.assertEqual(4, count_vowels("Україна"))
AssertionError: 4 != 3

----------------------------------------------------------------------
Ran 20 tests in 0.003s

FAILED (failures=1)
```
Виправлення — переводимо текст у нижній регістр перед підрахунком:
```python
return sum(1 for char in text.lower() if char in VOWELS)
```

#### 5. Результат після виправлення (`python -m unittest -v`)
```text
test_all_figure_types (test_app.TestFigure.test_all_figure_types) ... ok
test_angles (test_app.TestFigure.test_angles) ... ok
test_figure_length (test_app.TestFigure.test_figure_length) ... ok
test_figure_type (test_app.TestFigure.test_figure_type) ... ok
test_negative_length (test_app.TestFigure.test_negative_length) ... ok
test_unknown_figure (test_app.TestFigure.test_unknown_figure) ... ok
test_zero_length (test_app.TestFigure.test_zero_length) ... ok
test_ask_number (test_app.TestInput.test_ask_number) ... ok
test_ask_number_invalid (test_app.TestInput.test_ask_number_invalid) ... ok
test_count_symbols (test_app.TestTextFunctions.test_count_symbols) ... ok
test_divide (test_app.TestTextFunctions.test_divide) ... ok
test_divide_by_zero (test_app.TestTextFunctions.test_divide_by_zero) ... ok
test_vowels_digits (test_app.TestTextFunctions.test_vowels_digits) ... ok
test_vowels_empty (test_app.TestTextFunctions.test_vowels_empty) ... ok
test_vowels_english (test_app.TestTextFunctions.test_vowels_english) ... ok
test_vowels_ukrainian (test_app.TestTextFunctions.test_vowels_ukrainian) ... ok
test_empty_name (test_app.TestValidation.test_empty_name) ... ok
test_negative_and_zero (test_app.TestValidation.test_negative_and_zero) ... ok
test_not_a_number (test_app.TestValidation.test_not_a_number) ... ok
test_valid_number (test_app.TestValidation.test_valid_number) ... ok

----------------------------------------------------------------------
Ran 20 tests in 0.001s

OK
```

#### 6. `subTest` та `mock`
**`subTest`** використано в `test_angles` і `test_all_figure_types`: один тест перебирає всі типи фігур. Якщо один набір даних не пройде, unittest покаже саме його (наприклад `figure='трикутник'`), а решта наборів усе одно перевіряться.
```python
def test_angles(self):
    expected = {"квадрат": 4, "прямокутник": 4, "трикутник": 3}
    for figure_type, angles in expected.items():
        with self.subTest(figure=figure_type):
            self.assertEqual(angles, Figure(figure_type, 1).get_angles)
```
**`mock`** (`unittest.mock.patch`) використано для функції `ask_number`, яка викликає `input()`. `patch` підміняє `builtins.input`, тож тест не чекає введення з клавіатури, а ми перевіряємо і результат, і те, що `input` викликали рівно один раз:
```python
@patch("builtins.input", return_value="5")
def test_ask_number(self, mock_input):
    self.assertEqual(5.0, ask_number())
    mock_input.assert_called_once()
```

---
### Висновок:
- **Що зроблено:** написано функції з перевіркою даних, клас `Figure` з методом `get_angles` і 20 юніт-тестів на `unittest` (зокрема з `setUp`/`tearDown`/`setUpClass`, `subTest`, `mock`).
- **Чи досягнуто мети:** так, усі тести проходять.
- **Нові знання:** різниця між `assert` і `raise ValueError`, життєвий цикл тесту, перевірка винятків через `assertRaises`, підміна `input()` через `patch`.
- **Чи вдалось відповісти на всі запитання:** так.
- **Чи вдалося виконати всі завдання:** так, включно із завданнями зі :star: та :fire:.
- **Складності:** тест виявив, що підрахунок голосних не враховував великі літери; помилку виправлено.
- **Feedback:** формат здачі через GitHub зручний.
- **Suggestions:** додати більше прикладів із `mock` для зовнішніх сервісів.
