import sys

from main import (
    main,
    process_file_example,
    process_single_action,
    process_string_example,
)
from models import Action


def test_process_single_action_valid(monkeypatch, capsys):
    inputs = iter(["2024-01-15", "А123ВС77"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    action = process_single_action()
    assert isinstance(action, Action)
    assert action.plate == "А123ВС77"
    assert "[2024-01-15] А123ВС77" in capsys.readouterr().out


def test_process_single_action_invalid_date(monkeypatch, capsys):
    inputs = iter(["invalid", "А123ВС77"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert process_single_action() is None
    assert "error: date" in capsys.readouterr().out


def test_process_single_action_invalid_plate(monkeypatch, capsys):
    inputs = iter(["2024-01-15", "BAD"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert process_single_action() is None
    assert "error: plate" in capsys.readouterr().out


def test_process_string_example(capsys):
    actions = process_string_example()
    assert len(actions) == 4
    assert "Обработка набора из строки" in capsys.readouterr().out


def test_process_file_example_valid(tmp_path, capsys):
    file_path = tmp_path / "actions.txt"
    file_path.write_text("2024-01-15;А123ВС77\n", encoding="utf-8")

    actions = process_file_example(str(file_path))
    assert len(actions) == 1
    assert "А123ВС77" in capsys.readouterr().out


def test_process_file_example_empty(tmp_path, capsys):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    actions = process_file_example(str(file_path))
    assert actions == []
    assert "Нет данных для обработки" in capsys.readouterr().out


def test_main_end_to_end(monkeypatch, tmp_path, capsys):
    file_path = tmp_path / "actions.txt"
    file_path.write_text("2024-01-20;Т222УУ99\n", encoding="utf-8")

    inputs = iter(["2024-01-15", "А123ВС77"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr(sys, "argv", ["main.py", str(file_path)])

    main()
    out = capsys.readouterr().out
    assert "Всего записей: 6" in out
    assert "Т222УУ99" in out
