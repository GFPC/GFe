Команды выполняются из корня проекта.

## Profiling
```bash
python -m cProfile -s cumtime src/main.py
```

## Flame chart
```bash
pip install viztracer
viztracer -o result.json src/main.py
vizviewer result.json
```

## Flame graph
```bash
vizviewer result.json
```
В браузере выделить мышью участок с вызовами и внизу открыть вкладку `Slice Flamegraph`.
