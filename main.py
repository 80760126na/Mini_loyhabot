import asyncio
import logging
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.enums import ParseMode, ChatAction
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup, Message
from aiogram.client.default import DefaultBotProperties
from config import TOKEN

dp = Dispatcher()
bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))

# --- /start ---
@dp.message(CommandStart())
async def start_handler(message: Message, bot: Bot):
    await bot.send_chat_action(message.chat.id, ChatAction.TYPING)
    await asyncio.sleep(2)

    kb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📷 Rasm")],
            [KeyboardButton(text="📍 Lokatsiya")],
            [KeyboardButton(text="ℹ️ Ma’lumot")]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )

    await message.answer("Assalomu alaykum! Tanlang:", reply_markup=kb)


# --- 📷 Rasm ---
@dp.message(F.text == "📷 Rasm")
async def photo_handler(message: Message):
    await message.bot.send_chat_action(message.chat.id, ChatAction.UPLOAD_PHOTO)
    await asyncio.sleep(1)

    photo_url = "https://picsum.photos/400/300"
    await message.answer_photo(photo=photo_url, caption="Bu siz so‘ragan rasm 📸")


# --- 📍 Lokatsiya ---
@dp.message(F.text == "📍 Lokatsiya")
async def location_handler(message: Message):
    # Toshkent markazi koordinatalari
    latitude = 41.311081
    longitude = 69.240562
    await message.answer_location(latitude=latitude, longitude=longitude)


# --- ℹ️ Ma’lumot ---
@dp.message(F.text == "ℹ️ Ma’lumot")
async def info_handler(message: Message):
    inline_kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🌐 Telegram", url="https://t.me")],
            [InlineKeyboardButton(text="✅ Tasdiqlash", callback_data="confirm")]
        ]
    )
    await message.answer("Quyidagi tugmalardan birini tanlang:", reply_markup=inline_kb)


# --- Callback: Tasdiqlash ---
@dp.callback_query(F.data == "confirm")
async def confirm_callback(callback):
    await callback.answer("Tasdiqlandi ✅")
    await callback.message.edit_text("Rahmat! Tasdiq berdingiz.")


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
