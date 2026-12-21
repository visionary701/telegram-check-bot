import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, Message

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHECK_CHANNEL = os.environ["CHECK_CHANNEL"]
CHECK_CHANNEL_LINK = os.environ["CHECK_CHANNEL_LINK"]
POST_CHANNEL = os.environ["POST_CHANNEL"]

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Kanalga obuna bo‘lish", url=CHECK_CHANNEL_LINK)]
        ]
    )
    await message.answer(
        f"Assalomu alaykum! Avval {CHECK_CHANNEL} kanaliga obuna bo‘ling.",
        reply_markup=keyboard,
    )


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
