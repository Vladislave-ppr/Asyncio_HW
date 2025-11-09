import asyncio
import aiosqlite
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'characters.db')

async def create_table():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            CREATE TABLE IF NOT EXISTS people (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                height TEXT,
                mass TEXT,
                hair_color TEXT,
                eye_color TEXT,
                birth_year TEXT,
                gender TEXT
            )
        ''')
        await db.commit()

if __name__ == "__main__":
    asyncio.run(create_table())
