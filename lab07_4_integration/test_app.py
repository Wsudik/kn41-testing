import json
import sqlite3

import pytest

from app import create_app, export_tasks, init_db, load_export

pytestmark = pytest.mark.integration


@pytest.fixture
def resources(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    app = create_app(db_path, export_path)
    return app.test_client(), db_path, export_path


def db_titles(db_path):
    with sqlite3.connect(db_path) as connection:
        return [row[0] for row in connection.execute("SELECT title FROM tasks ORDER BY id")]


# --- HTTP -> SQLite -> JSON -------------------------------------------------
def test_create_task(resources):
    client, db_path, export_path = resources

    response = client.post("/tasks", json={"title": "Вивчити pytest"})

    assert response.status_code == 201
    assert response.get_json()["title"] == "Вивчити pytest"
    assert db_titles(db_path) == ["Вивчити pytest"]
    assert load_export(export_path)[0]["title"] == "Вивчити pytest"


def test_get_tasks(resources):
    client, _, _ = resources
    client.post("/tasks", json={"title": "Перше завдання"})
    client.post("/tasks", json={"title": "Друге завдання"})

    response = client.get("/tasks")

    assert response.status_code == 200
    assert [task["title"] for task in response.get_json()] == [
        "Перше завдання",
        "Друге завдання",
    ]


def test_two_tasks_order_in_db(resources):
    client, db_path, export_path = resources
    first = client.post("/tasks", json={"title": "А"}).get_json()
    second = client.post("/tasks", json={"title": "Б"}).get_json()

    assert first["id"] < second["id"]
    assert db_titles(db_path) == ["А", "Б"]
    assert [task["title"] for task in load_export(export_path)] == ["А", "Б"]


@pytest.mark.parametrize("payload", [{}, {"title": ""}, {"title": "   "}, None])
def test_create_task_requires_title(resources, payload):
    client, db_path, export_path = resources

    response = client.post("/tasks", json=payload)

    assert response.status_code == 400
    assert "title" in response.get_json()["error"]
    assert db_titles(db_path) == []
    assert not export_path.exists()


def test_delete_task(resources):
    client, db_path, export_path = resources
    keep = client.post("/tasks", json={"title": "Залишити"}).get_json()
    remove = client.post("/tasks", json={"title": "Видалити"}).get_json()

    response = client.delete(f"/tasks/{remove['id']}")

    assert response.status_code == 200
    assert response.get_json() == {"deleted": remove["id"]}
    assert db_titles(db_path) == ["Залишити"]
    assert load_export(export_path) == [{"id": keep["id"], "title": "Залишити"}]


def test_delete_missing_task(resources):
    client, _, _ = resources

    response = client.delete("/tasks/999")

    assert response.status_code == 404


# --- файли --------------------------------------------------------------------
def test_export_empty_list(tmp_path):
    db_path = tmp_path / "tasks.db"
    export_path = tmp_path / "tasks.json"
    init_db(db_path)

    export_tasks(db_path, export_path)

    assert json.loads(export_path.read_text(encoding="utf-8")) == []


def test_corrupted_json_file(tmp_path):
    export_path = tmp_path / "tasks.json"
    export_path.write_text("[{\"id\": 1, \"title\": ", encoding="utf-8")

    with pytest.raises(ValueError, match="Пошкоджений JSON"):
        load_export(export_path)


def test_export_overwrites_corrupted_file(resources):
    client, _, export_path = resources
    export_path.write_text("не JSON", encoding="utf-8")

    client.post("/tasks", json={"title": "Нове"})

    assert load_export(export_path)[0]["title"] == "Нове"
