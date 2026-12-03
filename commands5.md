# Инструменты анализа и тестирования (Лабораторная работа 5)

Все команды выполняются из корня проекта (`C:\Users\greg\Downloads\GFe`).

## 1. Модульное тестирование и покрытие кода (`pytest`, `pytest-cov`)

Запуск всех тестов с отчётом покрытия по строкам:
```powershell
.\.venv\Scripts\pytest.exe --cov=src --cov-report=term-missing
```

Генерация HTML-отчёта покрытия (сохраняется в `htmlcov/`):
```powershell
.\.venv\Scripts\pytest.exe --cov=src --cov-report=html
```

## 2. Динамический анализ и профилирование

Замер времени выполнения каждого теста:
```powershell
.\.venv\Scripts\pytest.exe --durations=0
```

Профилирование времени выполнения функций программы (`cProfile`):
```powershell
.\.venv\Scripts\python.exe -m cProfile -s cumtime src/main.py
```

## 3. Статический анализ кода

Проверка стиля и синтаксиса (PEP 8, неиспользуемые импорты и переменные):
```powershell
.\.venv\Scripts\flake8.exe src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

Глубокий статический анализ и оценка качества кода:
```powershell
.\.venv\Scripts\pylint.exe src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

Статическая проверка типов:
```powershell
.\.venv\Scripts\mypy.exe src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

Поиск потенциальных проблем безопасности:
```powershell
.\.venv\Scripts\bandit.exe -q src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

## 4. Метрики сложности и поддерживаемости (`radon`)

Цикломатическая сложность (CC):
```powershell
.\.venv\Scripts\radon.exe cc -s -a src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

Индекс поддерживаемости (MI):
```powershell
.\.venv\Scripts\radon.exe mi -s src/main.py src/models.py src/parsers.py src/storage.py src/validators.py
```

## 5. Генерация UML-диаграммы классов (`pyreverse`)

В формате Mermaid (`classes_GFe.mmd`, `packages_GFe.mmd`):
```powershell
.\.venv\Scripts\pyreverse.exe -o mmd -p GFe src/models.py src/storage.py src/parsers.py src/validators.py src/main.py
```

В формате PlantUML (`.puml`):
```powershell
.\.venv\Scripts\pyreverse.exe -o puml -p GFe src/models.py src/storage.py src/parsers.py src/validators.py src/main.py
```
