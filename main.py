import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (Message, CallbackQuery,
    InlineKeyboardMarkup, InlineKeyboardButton)
from config import TOKEN

bot = Bot(TOKEN)
dp = Dispatcher()

SERVICES = {
    "cut": ("Стрижка", 400),
    "beard": ("Борода", 250),
    "combo": ("Стрижка + борода", 600),
}
TIMES = ["10:00", "12:00", "14:00", "16:00", "18:00"]

def services_kb():
    rows = [[InlineKeyboardButton(text=f"{n} - {p} грн",
             callback_data=f"s:{k}")] for k, (n, p) in SERVICES.items()]
    return InlineKeyboardMarkup(inline_keyboard=rows)

def times_kb(service):
    rows = [[InlineKeyboardButton(text=t,
             callback_data=f"t:{service}:{t}")] for t in TIMES]
    return InlineKeyboardMarkup(inline_keyboard=rows)

@dp.message(CommandStart())
async def start(m: Message):
    await m.answer("Привіт! Обери послугу:", reply_markup=services_kb())

@dp.callback_query(F.data.startswith("s:"))
async def pick_service(c: CallbackQuery):
    service = c.data.split(":")[1]
    await c.message.edit_text("Обери час:", reply_markup=times_kb(service))
    await c.answer()

@dp.callback_query(F.data.startswith("t:"))
async def pick_time(c: CallbackQuery):
    _, service, time = c.data.split(":", 2)
    name, price = SERVICES[service]
    await c.message.edit_text(
        f"✅ Запис підтверджено!\n\n{name}\nЧас: {time}\nЦіна: {price} грн\n\n"
        "Чекаємо на вас!")
    await c.answer()

async def main():
    await dp.start_polling(bot)

asyncio.run(main())