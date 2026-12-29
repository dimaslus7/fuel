# Fuel — Учёт расхода топлива

[![Tests](https://github.com/dimaslus7/fuel/actions/workflows/tests.yml/badge.svg)](https://github.com/dimaslus7/fuel/actions/workflows/tests.yml)

Настольное приложение на Python и PyQt5 для расчёта затрат на топливо, хранения результатов в SQLite и построения диаграмм.

## Возможности

- Выбор автомобиля (Lada Vesta, Kia Rio, Hyundai Solaris, Toyota Camry, Skoda Octavia).
- Ввод года, пробега (км), расхода (л/100 км) и цены топлива (руб./л).
- Расчёт затрат: `пробег × расход / 100 × цена топлива`.
- Сохранение записей в локальную базу SQLite (`fuel.db`, создаётся автоматически).
- Столбчатая диаграмма с фильтрами по автомобилю и году.
- Интерактивность диаграммы и подпись разработчика.

### Пример расчёта

Для пробега 500 км, расхода 8 л/100 км и цены 50 руб./л: 500 × 8 / 100 × 50 = **2 000 руб.**

## Требования

Python 3.11+, PyQt5, SQLAlchemy, matplotlib, pytest. Полный список зависимостей приведён в `requirements.txt`.

## Установка и запуск

```bash
git clone https://github.com/dimaslus7/fuel.git
cd fuel
python -m venv .venv
```

Активация окружения:

```powershell
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

Установка зависимостей и запуск:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Тестирование

```bash
python -m pytest -v
```

Проверяются формула расчёта, обработка нажатия кнопки при пустом вводе, сохранение в БД, вывод результата, отрицательные значения и построение диаграммы. Для автоматических тестов используется отдельная база в памяти, а Qt работает без дисплея.

GitHub Actions автоматически выполняет тесты при push в main и pull request в main.

## Интерфейс

![Вкладка ввода данных](docs/input.png)
![Вкладка диаграммы](docs/chart.png)

## Структура проекта

- `main.py` — главное окно.
- `input_tab.py` — ввод и расчёт.
- `chart_tab.py` — диаграмма и фильтры.
- `database.py` — модель Trip и SQLite.
- `tests/` — автоматизированные тесты.
- `.github/workflows/tests.yml` — непрерывная интеграция.

## Автор

Слюсарев Дмитрий Александрович
