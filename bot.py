import asyncio
import logging

from aiogram.types import Message
from aiogram.filters import CommandStart

from config import TOKEN

from aiogram import Dispatcher, Bot


bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_answer(message: Message):
    await message.answer("Восаааап")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")