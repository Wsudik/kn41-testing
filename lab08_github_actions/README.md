# Звіт до роботи
## Тема: Автоматизація запуску тестів через GitHub Actions
### Мета роботи: навчитися створювати Workflow GitHub Actions з шаблону та вручну, запускати їх вручну (з параметром) і за розкладом, створювати кілька Workflow та завдань, використовувати умови `if:` та статусні баджі.

---
### Виконання роботи

**Файли роботи:**
- [`.github/workflows/python-app.yml`](../.github/workflows/python-app.yml) — Workflow на основі шаблону `Python application`;
- [`.github/workflows/tests.yml`](../.github/workflows/tests.yml) — Workflow, що запускає тести робіт 07.1–07.4 та coverage;
- [`lab.py`](./lab.py) — програма з попередніх робіт, яку запускає Workflow.

#### 1. Workflow з шаблону `Python application`
За основу взяли шаблон `Python application` із вкладки `Actions` (`New workflow` → `Python application`), змінили назву (`name: KN41 Python application`) і доповнили власними кроками. Шаблон виконує кроки:
1. `actions/checkout` — завантажує код репозиторію у віртуальну машину;
2. `actions/setup-python` — встановлює Python потрібної версії;
3. `Install dependencies` — оновлює `pip` і встановлює пакети;
4. `Lint with flake8` — перевіряє код на синтаксичні помилки (збірка падає) та стиль (лише попередження);
5. замість кроку `pytest` у шаблоні додали власний крок запуску програми:
```yml
- name: Run Python # запускаємо програму з попередніх робіт
  run: |
    python ./lab08_github_actions/lab.py
```

#### 2. Ручний запуск з параметром і запуск за розкладом
```yml
on:
  workflow_dispatch:
    inputs:
      name:
        description: 'Хто запускає workflow'
        default: 'Executer'
        required: true
        type: string
  # щосереди о 07:15 UTC (https://crontab.guru/#15_7_*_*_3)
  schedule:
    - cron: '15 7 * * 3'
```

#### 3. Кілька Workflow і кілька завдань
У репозиторії два файли у `.github/workflows/`, тому у вкладці `Actions` відображаються два Workflow: `KN41 Python application` і `KN41 Tests and coverage`.

У `python-app.yml` три завдання (`build`, `name_one`, `name_two`), а `tests.yml` має окреме завдання для кожної роботи (`07.1 unittest`, `07.2 pytest`, `07.3 coverage`, `07.4 integration`).

#### 4. Умови `if:`
```yml
- name: Send greeting # виконується тільки коли передано ім'я
  if: github.event.inputs.name != 'Executer' && github.event_name == 'workflow_dispatch'
  run: echo "Hello ${{ github.event.inputs.name }}"

- name: Only on schedule # крок пропускається, якщо запуск не за розкладом
  if: github.event_name == 'schedule'
  run: echo "Запуск за розкладом (cron)"
```

#### 5. Баджі
Баджі обох Workflow додано у перший рядок головного [`README.md`](../README.md).

Поточний статус Workflow:

[![KN41 Python application](https://github.com/Wsudik/kn41-testing/actions/workflows/python-app.yml/badge.svg)](https://github.com/Wsudik/kn41-testing/actions/workflows/python-app.yml)
[![KN41 Tests and coverage](https://github.com/Wsudik/kn41-testing/actions/workflows/tests.yml/badge.svg)](https://github.com/Wsudik/kn41-testing/actions/workflows/tests.yml)

#### 6. Результати виконання
Усі запуски: [вкладка Actions](https://github.com/Wsudik/kn41-testing/actions). У вкладці відображаються два Workflow: `KN41 Python application` і `KN41 Tests and coverage`.

| № | Workflow | Подія | Результат |
|---|---|---|---|
| [#1](https://github.com/Wsudik/kn41-testing/actions/runs/46507255006) | KN41 Python application | `push` | ✅ success |
| [#1](https://github.com/Wsudik/kn41-testing/actions/runs/46507255003) | KN41 Tests and coverage | `push` | ✅ success |
| [#2](https://github.com/Wsudik/kn41-testing/actions/runs/46507573937) | KN41 Python application | `push` | ✅ success |
| [#2](https://github.com/Wsudik/kn41-testing/actions/runs/46507574502) | KN41 Tests and coverage | `push` | ✅ success |
| [#3](https://github.com/Wsudik/kn41-testing/actions/runs/46507779125) | KN41 Python application | `workflow_dispatch` (вручну, `name = Wsudik KN-41`) | ✅ success |

**Ручний запуск #3 з параметром** — завдання та кроки:
```text
Build and run lab program   success
    Set up job              success
    Run actions/checkout@v4 success
    Set up Python 3.12      success
    Install dependencies    success
    Lint with flake8        success
    Run Python              success
    Send greeting           success   <- виконано, бо передано ім'я
Run first Job               success
Run Second Job              success   (needs: name_one — запускається після першого)
    Second                  success
    Only on schedule        skipped   <- пропущено, бо запуск не за розкладом
```
Вивід кроку `Run Python` (програма [`lab.py`](./lab.py)):
```text
Python 3.12.16
квадрат      кутів: 4  периметр: 12
прямокутник  кутів: 4  периметр: 12
трикутник    кутів: 3  периметр: 9
```
Вивід кроку `Send greeting`:
```text
Run echo "Hello Wsudik KN-41"
Hello Wsudik KN-41
```
Крок `Lint with flake8` знайшов 0 помилок і 0 попереджень. Під час запусків через `push` крок `Send greeting` пропускається, бо параметр не передано.

**Workflow `KN41 Tests and coverage`**: 4 завдання (`07.1 unittest`, `07.2 pytest`, `07.3 coverage`, `07.4 integration`) пройшли успішно. Завдання `07.3 coverage` перевіряє поріг покриття 90% (`--cov-fail-under=90`, отримано 100%) і зберігає HTML/XML-звіти як артефакт `coverage-report`. Детальні результати покриття наведено у [звіті до роботи 07.3](../lab07_3_coverage/README.md).

---
### Висновок:
- **Що зроблено:** створено два Workflow GitHub Actions: з шаблону `Python application` (лінтинг, запуск програми, ручний запуск із параметром, cron, кілька завдань, умови) та Workflow для автоматичного запуску тестів і coverage з робіт 07.1–07.4; додано баджі.
- **Чи досягнуто мети:** так.
- **Нові знання:** структура YAML-файлу Workflow (`on`, `jobs`, `steps`), тригери `push`, `workflow_dispatch`, `schedule`, залежності між завданнями (`needs`), умови `if`, артефакти.
- **Чи вдалось відповісти на всі запитання:** так.
- **Чи вдалося виконати всі завдання:** так.
- **Складності:** потрібно було правильно вказати робочі папки (`working-directory`) для тестів кожної роботи. Cron-запуск налаштовано на середу, тому до першого запуску за розкладом крок `Only on schedule` пропускається.
- **Feedback:** формат зручний.
- **Suggestions:** —
