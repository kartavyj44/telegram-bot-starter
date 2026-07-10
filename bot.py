import asyncio
import sqlite3
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

db = sqlite3.connect("bot.db")
cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    username TEXT,
    first_seen TEXT
)
""")
db.commit()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    user_id = message.from_user.id
    username = message.from_user.username

    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    existing_user = cursor.fetchone()

    if existing_user is None:
        cursor.execute(
            "INSERT INTO users (user_id, username, first_seen) VALUES (?, ?, datetime('now'))",
            (user_id, username)
        )
        db.commit()
        await message.answer("Привет! Я твой первый бот🤖. Запомнил тебя!")
    else:
        await message.answer("С возвращением! Я тебя помню😊")

@dp.message(Command("mystats"))
async def cmd_mystats(message: types.Message):
    user_id = message.from_user.id

    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    existing_user = cursor.fetchone()

    if existing_user is None:
        await message.answer("Я тебя ещё не видел, напиши /start")
    else:
        await message.answer(f"Я тебя помню, впервые ты написал {existing_user[2]}")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("Я умею команды: /start, /help, /menu, /mystats")

@dp.message(Command("menu"))
async def cmd_menu(message: types.Message):
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Кнопка 1", callback_data="btn1")],
        [InlineKeyboardButton(text="Кнопка 2", callback_data= "btn2")]
    ])
    await message.answer("Выбери кнопку:", reply_markup=keyboard)

@dp.callback_query(lambda c: c.data == "btn1")
async def process_btn1(callback: types.CallbackQuery):
    await callback.answer("Ты нажал кнопку 1!")

@dp.callback_query(lambda c: c.data == "btn2")
async def process_btn2(callback: types.CallbackQuery):
    await callback.answer("Ты нажал кнопку 2!")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())