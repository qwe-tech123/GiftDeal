
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "9128470512:AAFNXVzAXv1fuj6FgIYbYLxmW7TaGts1XrM
"

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "👋 Добро пожаловать в GiftDeal!\n\n"
        "🎁 Мы помогаем проводить безопасные сделки "
        "с Telegram-подарками.\n\n"
        "Выбери нужную команду в меню."
    )


@dp.message(Command("instruction"))
async def instruction(message: Message):
    await message.answer(
        "📖 Инструкция GiftDeal\n\n"
        "1. Выберите нужную сделку.\n"
        "2. Ознакомьтесь с условиями.\n"
        "3. Следуйте указаниям бота."
    )


@dp.message(Command("sendgift"))
async def sendgift(message: Message):
    await message.answer(
        "🎁 Отправка подарка\n\n"
        "Пожалуйста, дождитесь дальнейших инструкций."
    )


@dp.message(Command("mydeals"))
async def mydeals(message: Message):
    await message.answer(
        "📋 Ваши сделки\n\n"
        "Пока у вас нет активных сделок."
    )


@dp.message(Command("profile"))
async def profile(message: Message):
    await message.answer(
        f"👤 Ваш профиль\n\n"
        f"ID: {message.from_user.id}\n"
        f"Username: @{message.from_user.username or 'не указан'}"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
