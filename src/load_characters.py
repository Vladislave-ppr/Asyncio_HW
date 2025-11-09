import asyncio
import aiohttp
import aiosqlite
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'characters.db')
SWAPI_URL = "https://swapi.dev/api/people/"

async def save_character(db, character):
    await db.execute(
        '''INSERT INTO people (name, height, mass, hair_color, eye_color, birth_year, gender)
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (
            character.get("name"),
            character.get("height"),
            character.get("mass"),
            character.get("hair_color"),
            character.get("eye_color"),
            character.get("birth_year"),
            character.get("gender")
        )
    )

async def main():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    async with aiosqlite.connect(DB_PATH) as db, aiohttp.ClientSession() as session:
        next_url = SWAPI_URL
        all_people = []

        while next_url:
            async with session.get(next_url) as response:
                data = await response.json()
                all_people.extend(data.get("results", []))
                next_url = data.get("next")

        for person in all_people:
            await save_character(db, person)

        await db.commit()

if __name__ == "__main__":
    asyncio.run(main())
