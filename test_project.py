from project import validate_amount, validate_date, calculate_balance


def test_validate_amount(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5000")
    assert validate_amount() == 5000


def test_validate_date(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2026-12-16")
    assert validate_date() == "2026-12-16"


def test_calculate_balance():
    assert calculate_balance(total_income=50000, total_expense=14500) == 35500
    assert calculate_balance(total_income=0, total_expense=0) == 0
