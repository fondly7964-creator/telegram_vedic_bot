print("BOT FILE STARTED")

import asyncio
import os
from pathlib import Path

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv
from openai import OpenAI

# 🔹 Гарантированно загружаем .env из текущей папки
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

print("✅ TELEGRAM_TOKEN загружен:", bool(TELEGRAM_TOKEN))
print("✅ OPENAI_API_KEY загружен:", bool(OPENAI_API_KEY))

if not TELEGRAM_TOKEN or not OPENAI_API_KEY:
    raise ValueError("❌ .env не загрузился или ключи пустые")

bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()
client = OpenAI(api_key=OPENAI_API_KEY)


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! 🤖\n"
        "Я Telegram-бот с ChatGPT.\n"
        "Просто напиши мне любой вопрос."
    )


@dp.message()
async def chat_with_gpt(message: types.Message):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": message.text}
        ]
    )
    await message.answer(response.choices[0].message.content)


from aiogram import F
from aiogram.types import Message

@dp.message(F.text)
async def handle_text(message: Message):
    await message.answer("Я тебя слышу ✅")
import asyncio

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())



