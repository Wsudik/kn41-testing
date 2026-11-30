[![KN41 Python application](https://github.com/Wsudik/kn41-testing/actions/workflows/python-app.yml/badge.svg)](https://github.com/Wsudik/kn41-testing/actions/workflows/python-app.yml)
[![KN41 Tests and coverage](https://github.com/Wsudik/kn41-testing/actions/workflows/tests.yml/badge.svg)](https://github.com/Wsudik/kn41-testing/actions/workflows/tests.yml)

# Тестування ПЗ та CI/CD (КН-41)
Лабораторні роботи з дисципліни «Тестування програмного забезпечення та комп'ютерних систем» за матеріалами [BobasB/it_college](https://github.com/BobasB/it_college).

| № | Робота | Папка зі звітом |
|---|---|---|
| 07.1 | Загальне тестування та юніт-тести | [lab07_1_unittest](./lab07_1_unittest/README.md) |
| 07.2 | Тестування з бібліотекою pytest | [lab07_2_pytest](./lab07_2_pytest/README.md) |
| 07.3 | Покриття коду (Coverage) | [lab07_3_coverage](./lab07_3_coverage/README.md) |
| 07.4 | Інтеграційне тестування | [lab07_4_integration](./lab07_4_integration/README.md) |
| 08 | Автоматизація запуску тестів через GitHub Actions | [lab08_github_actions](./lab08_github_actions/README.md) |

## Запуск
Проєкт оформлено як Poetry-проєкт (`pyproject.toml`), команди зібрано у `Makefile`:
```bash
poetry install
make test         # усі роботи
make unittest     # 07.1
make pytest       # 07.2
make coverage     # 07.3
make integration  # 07.4
```
