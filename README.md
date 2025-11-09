# Asyncio Homework (All Characters)

## Описание
Асинхронный проект для загрузки **всех** персонажей из Star Wars API (https://swapi.dev/api/people/)
и сохранения их в базу данных SQLite.

## Установка и запуск
1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```

2. Создайте таблицу в базе данных:
   ```bash
   python db/migrate_db.py
   ```

3. Загрузите все данные в базу:
   ```bash
   python src/load_characters.py
   ```

После запуска в папке `data/` появится файл `characters.db`,
в котором будут сохранены все персонажи из SWAPI.
