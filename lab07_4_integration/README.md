# Звіт до роботи
## Тема: Інтеграційне тестування: вебзастосунки, файли та бази даних
### Мета роботи: навчитися перевіряти спільну роботу кількох компонентів програми (Flask-маршрути, SQLite, JSON-файл) без підміни їх mock-об'єктами, використовуючи тимчасові ресурси pytest.

---
### Виконання роботи

**Файли роботи:**
- [`app.py`](./app.py) — Flask-застосунок: `GET /tasks`, `POST /tasks`, `DELETE /tasks/<id>`; збереження в SQLite та експорт у JSON;
- [`test_app.py`](./test_app.py) — інтеграційні тести (усі позначені маркером `integration`).

**Встановлення залежностей і запуск:**
```bash
poetry add flask
poetry add --group dev pytest
# або: pip install flask pytest

cd lab07_4_integration
poetry run pytest -v
poetry run pytest -m integration -v
poetry run pytest test_app.py::test_create_task -v
```

#### 1. Результат виконання pytest
```text
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0 -- .venv/bin/python
cachedir: .pytest_cache
rootdir: kn41_testing
configfile: pyproject.toml
collecting ... collected 12 items

test_app.py::test_create_task PASSED                                     [  8%]
test_app.py::test_get_tasks PASSED                                       [ 16%]
test_app.py::test_two_tasks_order_in_db PASSED                           [ 25%]
test_app.py::test_create_task_requires_title[payload0] PASSED            [ 33%]
test_app.py::test_create_task_requires_title[payload1] PASSED            [ 41%]
test_app.py::test_create_task_requires_title[payload2] PASSED            [ 50%]
test_app.py::test_create_task_requires_title[None] PASSED                [ 58%]
test_app.py::test_delete_task PASSED                                     [ 66%]
test_app.py::test_delete_missing_task PASSED                             [ 75%]
test_app.py::test_export_empty_list PASSED                               [ 83%]
test_app.py::test_corrupted_json_file PASSED                             [ 91%]
test_app.py::test_export_overwrites_corrupted_file PASSED                [100%]

============================== 12 passed in 0.19s ==============================
```

#### 2. Тимчасові ресурси
Fixture `resources` для кожного тесту створює окрему базу `tasks.db` і файл `tasks.json` у тимчасовій папці `tmp_path`. Тому тести не чіпають справжні дані й не залежать один від одного:
```python
@pytest.fixture
def resources(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    app = create_app(db_path, export_path)
    return app.test_client(), db_path, export_path
```

#### 3. Які компоненти взаємодіють у кожному тесті
| Тест | HTTP (Flask) | SQLite | JSON-файл |
|---|---|---|---|
| `test_create_task` | `POST /tasks` → 201 | запис з'явився в таблиці | завдання експортовано у файл |
| `test_get_tasks` | 2 × `POST`, потім `GET /tasks` → 200 | дані читаються з бази | — |
| `test_two_tasks_order_in_db` :star: | 2 × `POST` | порядок `А`, `Б` за `id` | той самий порядок у файлі |
| `test_create_task_requires_title` :star: | `POST` без `title` / з порожнім `title` → 400 | таблиця порожня | файл не створено |
| `test_delete_task` :fire: | `DELETE /tasks/<id>` → 200 | запис видалено | файл перезаписано без нього |
| `test_delete_missing_task` | `DELETE /tasks/999` → 404 | — | — |
| `test_export_empty_list` :star: | — | порожня таблиця | у файлі `[]` |
| `test_corrupted_json_file` :star: | — | — | пошкоджений JSON → `ValueError` |
| `test_export_overwrites_corrupted_file` | `POST /tasks` → 201 | запис у базі | пошкоджений файл замінено правильним JSON |

#### 4. Перевірки HTTP-відповіді, SQLite і JSON-файла
Один сценарій перевіряє весь ланцюжок від запиту до збережених даних:
```python
def test_create_task(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201                                  # HTTP
    assert response.get_json()["title"] == "Вивчити pytest"              # JSON-відповідь
    assert db_titles(db_path) == ["Вивчити pytest"]                      # SQLite
    assert load_export(export_path)[0]["title"] == "Вивчити pytest"      # JSON-файл
```
Новий маршрут `DELETE /tasks/<int:task_id>` (:fire:) і його тест:
```python
@app.delete("/tasks/<int:task_id>")
def delete_task(task_id: int):
    with sqlite3.connect(db_path) as connection:
        cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    if cursor.rowcount == 0:
        return jsonify({"error": "Завдання не знайдено"}), 404
    export_tasks(db_path, export_path)
    return jsonify({"deleted": task_id}), 200
```
```python
def test_delete_task(resources):
    client, db_path, export_path = resources
    keep = client.post("/tasks", json={"title": "Залишити"}).get_json()
    remove = client.post("/tasks", json={"title": "Видалити"}).get_json()

    response = client.delete(f"/tasks/{remove['id']}")

    assert response.status_code == 200
    assert db_titles(db_path) == ["Залишити"]
    assert load_export(export_path) == [{"id": keep["id"], "title": "Залишити"}]
```
Для пошкодженого JSON-файла додано функцію `load_export`, яка перетворює `json.JSONDecodeError` на зрозумілий `ValueError`.

#### 5. Юніт-тест, інтеграційний і системний тест
- **юніт-тест** перевіряє одну функцію ізольовано (як у роботах 07.1–07.3);
- **інтеграційний тест** перевіряє спільну роботу кількох компонентів: маршрут Flask + SQLite + файл;
- **системний тест** перевіряє програму майже так, як нею користується кінцевий користувач (запущений сервер, справжні HTTP-запити).

---
### Висновок:
- **Що зроблено:** протестовано Flask-застосунок із SQLite та експортом у JSON (12 інтеграційних тестів), додано маршрут `DELETE /tasks/<id>` і обробку пошкодженого JSON-файла.
- **Чи досягнуто мети:** так, усі тести проходять.
- **Нові знання:** тестовий клієнт Flask, тимчасові бази та файли через `tmp_path`, різниця між юніт-, інтеграційним і системним тестуванням.
- **Чи вдалось відповісти на всі запитання:** так.
- **Чи вдалося виконати всі завдання:** так, включно із завданнями зі :star: та :fire:.
- **Складності:** потрібно було врахувати, що при помилці валідації файл експорту не повинен створюватись.
- **Feedback:** формат зручний.
- **Suggestions:** додати приклад системного тесту із запущеним сервером.
