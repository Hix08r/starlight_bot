import aiosqlite

db_name = 'gifts.db'

async def main():
    async with aiosqlite.connect(db_name) as db:
        await db.execute("""
        create table if not exists gifts(
            id_user text,
            id_gift text,
            id_gifts INTEGER
            )
        """)
        await db.execute("""
        create table if not exists balances(
            id_user text,
            balance integer,
            games integer
            )
        """)
        await db.execute("""
        create table if not exists checksub(
        id_user text,
        subs BOOLEAN
            )
        """)
        await db.commit()

async def save_gifts(id_user: int, id_gift: int, id_gifts: int):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("INSERT INTO gifts (id_user, id_gift, id_gifts) VALUES (?, ?, ?)", (id_user, id_gift, id_gifts))
        await db.commit()

async def save_data(balance: int, games: int,id_user: int):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("INSERT INTO balances (balance, games, id_user) VALUES (?, ?, ?)", (balance, games, id_user))
        await db.commit()

async def get_user(id_user: int):
    async with aiosqlite.connect(db_name) as db:
        cursor = await db.execute("SELECT * FROM gifts WHERE id_user = ?", (id_user,))
        result = await cursor.fetchall()
        return result

async def get_gifts_id(id_user: int, id_gifts: int):
    async with aiosqlite.connect(db_name) as db:
        cursor = await db.execute("SELECT * FROM gifts WHERE id_user = ? AND gift_id = ?",(id_user, id_gifts))
        result = await cursor.fetchall()
        return result

async def get_balance(id_user: int):
    async with aiosqlite.connect(db_name) as db:
        cursor = await db.execute("SELECT balance FROM balances WHERE id_user = ?", (id_user,))
        result = await cursor.fetchone()
        return result

async def update_balance(id_user: int, new_balance: int):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("UPDATE balances SET balance = ? WHERE id_user = ?", (new_balance, id_user))
        await db.commit()

async def get_games(id_user: int):
    async with aiosqlite.connect(db_name) as db:
        cursor = await db.execute("SELECT games FROM balances WHERE id_user = ?", (id_user,))
        result = await cursor.fetchone()
        return result

async def update_games(id_user: int, new_games: int):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("UPDATE balances SET games = ? WHERE id_user = ?", (new_games, id_user))
        await db.commit()

async def delete_gift(id_user: int, id_gifts: int):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("DELETE FROM gifts WHERE rowid = (SELECT rowid FROM gifts WHERE id_user = ? AND id_gifts = ? LIMIT 1)", (str(id_user), id_gifts))
        await db.commit()

async def check_gift(id_user: int, id_gifts: int):
    async with aiosqlite.connect(db_name) as db:
        cursor = await db.execute("SELECT 1 FROM gifts WHERE id_user = ? AND id_gifts = ?", (id_user, id_gifts))
        result = await cursor.fetchone()
        return result is not None

