import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ChatMemberStatus
from aiogram.filters import CommandStart
from aiogram.types import CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, Message

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHECK_CHANNEL = os.environ["CHECK_CHANNEL"]
CHECK_CHANNEL_LINK = os.environ["CHECK_CHANNEL_LINK"]
POST_CHANNEL = os.environ["POST_CHANNEL"]

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

SUBSCRIBED_STATUSES = {
    ChatMemberStatus.MEMBER,
    ChatMemberStatus.ADMINISTRATOR,
    ChatMemberStatus.CREATOR,
}


def build_subscribe_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Kanalga obuna bo‘lish", url=CHECK_CHANNEL_LINK)],
            [InlineKeyboardButton(text="Obuna bo‘ldim", callback_data="check_sub")],
        ]
    )


async def is_user_subscribed(user_id: int) -> bool:
    try:
        member = await bot.get_chat_member(chat_id=CHECK_CHANNEL, user_id=user_id)
        logging.info("CHECK_CHANNEL=%s user=%s status=%s", CHECK_CHANNEL, user_id, member.status)
        return member.status in SUBSCRIBED_STATUSES
    except Exception as e:
        logging.exception("get_chat_member xatosi (%s): %s", CHECK_CHANNEL, e)
        return False


@dp.message(CommandStart())
async def cmd_start(message: Message) -> None:
    if message.from_user is None:
        return

    if await is_user_subscribed(message.from_user.id):
        await message.answer(
            f"Obuna tasdiqlandi! Keyingi bosqichga o‘tishingiz mumkin. Yangiliklar: {POST_CHANNEL}"
        )
        return

    await message.answer(
        f"Assalomu alaykum! Avval {CHECK_CHANNEL} kanaliga obuna bo‘ling.",
        reply_markup=build_subscribe_keyboard(),
    )


@dp.callback_query(F.data == "check_sub")
async def on_check_sub(callback: CallbackQuery) -> None:
    if callback.message is None:
        return

    if await is_user_subscribed(callback.from_user.id):
        await callback.answer("Obuna tasdiqlandi!", show_alert=False)
        await callback.message.edit_text(
            f"Rahmat, obuna tasdiqlandi! Keyingi bosqichga o‘tdingiz ({POST_CHANNEL})."
        )
    else:
        await callback.answer(
            "Hali obuna bo‘lmagansiz. Avval kanalga kiring.",
            show_alert=True,
        )


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

