"""Початковий набір тестів (ДО доповнення): перевіряє лише трикутник.

Цей файл не збирається pytest автоматично (назва не test_*), його запускають явно:
    pytest check_triangle_only.py
"""
from app import Figure


def test_triangle_angles():
    assert Figure("трикутник", 1).get_angles == 3
