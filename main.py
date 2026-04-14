import os
import asyncio
import google.generativeai as genai
from aiogram import Bot, Dispatcher, Router, types
from command import router as cmd_router
from database import init_db


TOKEN = os.environ['BOT_TOKEN']
GEMINI_KEY = os.environ['GEMINI_KEY']

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel(
    model_name='gemini-2.5-flash',
    system_instruction="You are a Gemini AI-based bot, modified by Akhmedov Shamil."
)

bot = Bot(token=TOKEN)
dp = Dispatcher()
chats = {}

# Роутер для Gemini-ответов
ai_router = Router()


@ai_router.message()
async def handle_message(message: types.Message, chats: dict, model):
    if not message.text:
        return

    user_id = message.from_user.id
    if user_id not in chats:
        chats[user_id] = model.start_chat(history=[])

    await bot.send_chat_action(message.chat.id, "typing")

    try:
        response = await asyncio.to_thread(
            chats[user_id].send_message, message.text
        )
        await message.answer(response.text)
    except Exception as e:
        print(f"Error: {e}")
        await message.answer("⏳ Лимит исчерпан, подожди минутку!")


# ⬇️ ПОРЯДОК ВАЖЕН! Сначала команды, потом AI
dp.include_router(cmd_router)  # 1️⃣ команды — первый приоритет
dp.include_router(ai_router)   # 2️⃣ AI — ловит всё остальное


async def main():
    init_db()
    print("Бот запущен!")
    await bot.set_my_commands([
        types.BotCommand(command="start", description="Start dialog"),
        types.BotCommand(command="help", description="Help"),
        types.BotCommand(command="about", description="About the bot"),
        types.BotCommand(command="stats", description="Number of users"),
        types.BotCommand(command="reset", description="Clear memory"),
    ])
    await dp.start_polling(bot, chats=chats, model=model)


if __name__ == "__main__":
    asyncio.run(main())