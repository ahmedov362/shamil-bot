from aiogram import Router, types
from aiogram.filters import CommandStart, Command
from database import add_user, get_stats

router = Router()


@router.message(CommandStart())
async def start(message: types.Message, chats: dict, model):
    user_id = message.from_user.id
    username = message.from_user.first_name
    chats[user_id] = model.start_chat(history=[])
    add_user(user_id, username)
    await message.answer(
        "Привет! 🤖\n"
        "Я бот с ИИ от Шамиля.\n"
        "Напиши мне что угодно — я отвечу!"
    )


@router.message(Command("help"))
async def help_cmd(message: types.Message):
    await message.answer(
        "/start - начать диалог\n"
        "/stats - количество пользователей\n"
        "/about - информация о боте\n"
        "/reset - очистить память"
    )


@router.message(Command("about"))
async def about(message: types.Message):
    await message.answer(
        "🤖 ШамильБот v1.0\n"
        "Создатель: Ахмедов Шамиль\n"
        "Город: Каспийск, Дагестан\n"
        "Движок: Gemini AI"
    )


@router.message(Command("stats"))
async def stats(message: types.Message):
    total_users, total_messages = get_stats()
    await message.answer(
        f"📊 Статистика:\n"
        f"👥 Пользователей: {total_users}\n"
        f"💬 Сообщений: {total_messages}"
    )


@router.message(Command("reset"))
async def reset(message: types.Message, chats: dict, model):
    user_id = message.from_user.id
    chats[user_id] = model.start_chat(history=[])
    await message.answer("✅ Память бота очищена!")