# bot.py
# Sibirská Sauna VIP Telegram Bot
# pip install aiogram==3.7.0

import asyncio
import logging
from datetime import datetime

from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)
from aiogram.filters import CommandStart

# ==========================================
# НАСТРОЙКИ
# ==========================================

TOKEN = "6657423087:AAEy_S_f0ae6OFb1WNkC7YFcQV4aAnxdHSo"
ADMIN_ID = 1816957208

# ==========================================
# ЗАПУСК
# ==========================================

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ==========================================
# ТЕКСТЫ
# ==========================================

WELCOME = """
🔥 *Sibirská Sauna VIP*

Добро пожаловать в атмосферу отдыха, жара и удовольствия.

Выберите язык:
"""

MAIN_TEXT = """
🌿 *Sibirská Sauna Premium*

Выберите нужный раздел ниже:
"""

PRICE_TEXT = """
💰 *Прайс-лист*

🧖 Баня — 1500 Kč / час  
🌿 Веник — от 400 Kč  
🔥 Пармастер — 1400 Kč / час  
💆 Массаж — 1200 Kč / час  
🦞 Раки — 1300 Kč / кг  
🍗 Шашлык куриный — 600 Kč / 500 г  
🍺 Пиво разливное — 140 Kč / литр  
🐟 Рыба — в ассортименте
"""

FOOD_TEXT = """
🍽 *Меню кухни*

🦞 Раки  
🍗 Шашлык  
🍺 Пиво  
🐟 Рыба  
🍋 Закуски  
🍊 Фрукты / чай
"""

SERVICE_TEXT = """
🧖 *Услуги*

🔥 Баня  
🌿 Веники  
💆 Массаж  
🔥 Пармастер  
🛁 Джакузи  
❄️ Холодный бассейн
"""

ADDRESS_TEXT = """
📍 *Адрес*

Praha 6, Bubeneč  
Schwaigerova 29/4

🕗 Работаем ежедневно: 08:00 – 22:00
"""

PAY_TEXT = """
💳 *Предоплата*

Счёт: `2502261816/2010`

После оплаты отправьте скрин администратору.
"""

CONTACT_TEXT = """
☎️ *Связаться с нами*

Telegram: @Sibirska_Sauna
"""

BOOK_TEXT = """
📅 *Отправьте заявку одним сообщением:*

Дата:
Время:
Сколько часов:
Количество гостей:
Имя:
Телефон:
"""

# ==========================================
# КНОПКИ
# ==========================================

def lang_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")],
            [InlineKeyboardButton(text="🇺🇦 Українська", callback_data="lang_ua")],
            [InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")],
            [InlineKeyboardButton(text="🇨🇿 Čeština", callback_data="lang_cz")],
        ]
    )

def menu_keyboard():
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="📅 Бронь", callback_data="book")],
            [InlineKeyboardButton(text="💰 Цены", callback_data="price")],
            [InlineKeyboardButton(text="🍺 Меню", callback_data="food")],
            [InlineKeyboardButton(text="🧖 Услуги", callback_data="service")],
            [InlineKeyboardButton(text="📍 Адрес", callback_data="map")],
            [InlineKeyboardButton(text="💳 Предоплата", callback_data="pay")],
            [InlineKeyboardButton(text="☎️ Контакты", callback_data="contact")],
        ]
    )

# ==========================================
# СТАРТ
# ==========================================

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        WELCOME,
        reply_markup=lang_keyboard(),
        parse_mode="Markdown"
    )

# ==========================================
# ЯЗЫК
# ==========================================

@dp.callback_query(F.data.startswith("lang_"))
async def choose_lang(call: CallbackQuery):
    await call.message.answer(
        MAIN_TEXT,
        reply_markup=menu_keyboard(),
        parse_mode="Markdown"
    )
    await call.answer()

# ==========================================
# КНОПКИ
# ==========================================

@dp.callback_query(F.data == "price")
async def price(call: CallbackQuery):
    await call.message.answer(PRICE_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "food")
async def food(call: CallbackQuery):
    await call.message.answer(FOOD_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "service")
async def service(call: CallbackQuery):
    await call.message.answer(SERVICE_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "map")
async def map_func(call: CallbackQuery):
    await call.message.answer(ADDRESS_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "pay")
async def pay(call: CallbackQuery):
    await call.message.answer(PAY_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "contact")
async def contact(call: CallbackQuery):
    await call.message.answer(CONTACT_TEXT, parse_mode="Markdown")
    await call.answer()

@dp.callback_query(F.data == "book")
async def book(call: CallbackQuery):
    await call.message.answer(BOOK_TEXT, parse_mode="Markdown")
    await call.answer()

# ==========================================
# ЗАЯВКИ
# ==========================================

@dp.message()
async def booking(message: Message):
    if not message.text:
        return

    if message.text.startswith("/"):
        return

    username = message.from_user.username or "нет username"
    now = datetime.now().strftime("%d.%m.%Y %H:%M")

    text = (
        f"🔥 *НОВАЯ ЗАЯВКА*\n\n"
        f"📅 {now}\n"
        f"👤 Клиент: {message.from_user.full_name}\n"
        f"📩 Username: @{username}\n\n"
        f"📝 Сообщение:\n{message.text}"
    )

    await bot.send_message(
        ADMIN_ID,
        text,
        parse_mode="Markdown"
    )

    await message.answer(
        "✅ Ваша заявка отправлена администратору.\nМы скоро свяжемся с вами 🤝"
    )

# ==========================================
# MAIN
# ==========================================

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
