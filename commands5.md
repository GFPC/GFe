# Инструменты анализа и тестирования (Лабораторная работа 5)

Все команды выполняются из корня проекта (`C:\Users\greg\Downloads\GFe`).

## 1. Модульное тестирование и покрытие кода (`pytest`, `pytest-cov`)

Запуск всех тестов с отчётом покрытия по строкам:
```powershell
.\.venv\Scripts\pytest.exe --cov=. --cov-report=term-missing
```

Генерация HTML-отчёта покрытия (сохраняется в `htmlcov/`):
```powershell
.\.venv\Scripts\pytest.exe --cov=. --cov-report=html
```

## 2. Динамический анализ и профилирование

Замер времени выполнения каждого теста:
```powershell
.\.venv\Scripts\pytest.exe --durations=0
```

Профилирование времени выполнения функций программы (`cProfile`):
```powershell
.\.venv\Scripts\python.exe -m cProfile -s cumtime main.py
```

## 3. Статический анализ кода

Проверка стиля и синтаксиса (PEP 8, неиспользуемые импорты и переменные):
```powershell
.\.venv\Scripts\flake8.exe main.py models.py parsers.py storage.py validators.py
```

Глубокий статический анализ и оценка качества кода:
```powershell
.\.venv\Scripts\pylint.exe main.py models.py parsers.py storage.py validators.py
```

Статическая проверка типов:
```powershell
.\.venv\Scripts\mypy.exe main.py models.py parsers.py storage.py validators.py
```

Поиск потенциальных проблем безопасности:
```powershell
.\.venv\Scripts\bandit.exe -q main.py models.py parsers.py storage.py validators.py
```

## 4. Метрики сложности и поддерживаемости (`radon`)

Цикломатическая сложность (CC):
```powershell
.\.venv\Scripts\radon.exe cc -s -a main.py models.py parsers.py storage.py validators.py
```

Индекс поддерживаемости (MI):
```powershell
.\.venv\Scripts\radon.exe mi -s main.py models.py parsers.py storage.py validators.py
```

## 5. Генерация UML-диаграммы классов (`pyreverse`)

В формате Mermaid (`classes_GFe.mmd`, `packages_GFe.mmd`):
```powershell
.\.venv\Scripts\pyreverse.exe -o mmd -p GFe models.py storage.py parsers.py validators.py main.py
```

В формате PlantUML (`.puml`):
```powershell
.\.venv\Scripts\pyreverse.exe -o puml -p GFe models.py storage.py parsers.py validators.py main.py
```
