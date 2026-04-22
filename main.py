import asyncio
from aiogram import Dispatcher, Bot
from roueter import router
from dbgifts import main as db
from dotenv import load_dotenv
import os

load_dotenv()
Token = os.getenv("TOKEN")

dp = Dispatcher()
dp.include_router(router)

async def main():
    bot = Bot(token=Token)
    await db()
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
