# Telegram Bot Starter

Простой Telegram-бот на Python с использованием aiogram и SQLite.

## Возможности
- `/start` — регистрация пользователя, приветствие
- `/help` — список доступных команд
- `/menu` — инлайн-меню с кнопками
- `/mystats` — показывает дату первого обращения к боту

## Технологии
- Python 3
- aiogram (асинхронная библиотека для Telegram Bot API)
- SQLite (хранение данных пользователей)
- python-dotenv (безопасное хранение токена)

## Как запустить
1. Установить зависимости: `pip install aiogram python-dotenv`
2. Создать файл `.env` с переменной `BOT_TOKEN=твой_токен`
3. Запустить: `python bot.py`
