import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from database import init_database, add_user
BOT_TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()



@dp.message(CommandStart())                                                                                                                                                                                                                                             
async def start(message: Message):
    add_user(   
        message.from_user.id,
        message.from_user.username,
        message.from_user.full_name
    )
    await message.answer(
        "🌸 Добро пожаловать в «Работа в кармане»!\n\n"
        "🎒 Здесь собраны фриланс-заказы "
        "и удалённые вакансии.\n\n"
        "Выберите команду:\n"
        "/jobs — Найти работу\n"
        "/subscribe — Оформить подписку\n"
        "/profile — Моя анкета\n"
        "/portfolio — Моё портфолио\n"
        "/help — Помощь"
    )


@dp.message(Command("jobs"))
async def jobs(message: Message):
    await message.answer("🌷 Скоро здесь появятся свежие вакансии!")


@dp.message(Command("subscribe"))
async def subscribe(message: Message):
    await message.answer("💳 Подписка — 45 000 сум в месяц.")


@dp.message(Command("profile"))
async def profile(message: Message):
    await message.answer("👤 Раздел регистрации скоро откроется.")


@dp.message(Command("portfolio"))
async def portfolio(message: Message):
    await message.answer("💼 Здесь будет ваше портфолио.")


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("❤️ Добро пожаловать! Мы поможем найти работу.")


async def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")
    bot = Bot(token=BOT_TOKEN)
    init_database()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
