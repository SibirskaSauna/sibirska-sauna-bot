# bot.py
# SIBIRSKA SAUNA VERIFIED FINAL
# aiogram==3.7.0

import asyncio
import logging
import json
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

# ======================================
# CONFIG
# ======================================

TOKEN = "6657423087:AAEy_S_f0ae6OFb1WNkC7YFcQV4aAnxdHSo"
ADMIN_ID = 1816957208
LANG_FILE = "users_lang.json"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ======================================
# STORAGE
# ======================================

def load_lang():
    if os.path.exists(LANG_FILE):
        try:
            with open(LANG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_lang():
    with open(LANG_FILE, "w", encoding="utf-8") as f:
        json.dump(users_lang, f, ensure_ascii=False)

users_lang = load_lang()

# ======================================
# TEXTS
# ======================================

TEXTS = {
    "ru": {
        "welcome": "🔥 Добро пожаловать в SIBIRSKÁ SAUNA\nLuxury отдых в сердце Праги.\n\nВыберите язык:",
        "menu": "🔥 Главное меню:",
        "book": "📅 Отправьте заявку:\n\nДата:\nВремя:\nСколько часов:\nКоличество гостей:\nИмя:\nТелефон:",
        "prices": "💰 Баня 1500 Kč/час\n💆 Массаж 1400 Kč/час\n🔥 Пармастер 1400 Kč/час\n🌿 Веник от 400 Kč",
        "services": "🧖 Баня\n💆 Массаж\n🔥 Пармастер\n🌿 Веники",
        "food": "🍺 Пиво\n🍖 Шашлык\n🐟 Рыба\n🦞 Раки",
        "vip": "⭐ VIP отдых:\nПарение + массаж + приватная атмосфера.",
        "address": "📍 Praha 6, Bubeneč\nSchwaigerova 29/4",
        "contact": "☎️ +420 728 400 195\nTelegram: @Sibirska_Sauna",
        "sent": "✅ Заявка отправлена администратору!",
        "approved": "✅ Ваша бронь подтверждена!",
        "declined": "❌ Это время занято. Напишите другое время."
    },

    "en": {
        "welcome": "🔥 Welcome to SIBIRSKÁ SAUNA\nLuxury relaxation in Prague.\n\nChoose language:",
        "menu": "🔥 Main menu:",
        "book": "📅 Send booking request:\n\nDate:\nTime:\nHours:\nGuests:\nName:\nPhone:",
        "prices": "💰 Sauna 1500 Kč/hour\n💆 Massage 1400 Kč/hour\n🔥 Steam Master 1400 Kč/hour\n🌿 Broom from 400 Kč",
        "services": "🧖 Sauna\n💆 Massage\n🔥 Steam Master\n🌿 Brooms",
        "food": "🍺 Beer\n🍖 BBQ\n🐟 Fish\n🦞 Crayfish",
        "vip": "⭐ VIP rest:\nSteam + massage + privacy.",
        "address": "📍 Praha 6, Bubeneč\nSchwaigerova 29/4",
        "contact": "☎️ +420 728 400 195\nTelegram: @Sibirska_Sauna",
        "sent": "✅ Request sent!",
        "approved": "✅ Your booking is confirmed!",
        "declined": "❌ This time is unavailable. Send another time."
    },

    "cz": {
        "welcome": "🔥 Vítejte v SIBIRSKÁ SAUNA\nLuxusní relax v Praze.\n\nVyberte jazyk:",
        "menu": "🔥 Hlavní menu:",
        "book": "📅 Pošlete rezervaci:\n\nDatum:\nČas:\nKolik hodin:\nPočet hostů:\nJméno:\nTelefon:",
        "prices": "💰 Sauna 1500 Kč/hod\n💆 Masáž 1400 Kč/hod\n🔥 Parní mistr 1400 Kč/hod\n🌿 Metla od 400 Kč",
        "services": "🧖 Sauna\n💆 Masáž\n🔥 Parní mistr\n🌿 Metly",
        "food": "🍺 Pivo\n🍖 Šašlik\n🐟 Ryba\n🦞 Raci",
        "vip": "⭐ VIP relax:\nPára + masáž + soukromí.",
        "address": "📍 Praha 6, Bubeneč\nSchwaigerova 29/4",
        "contact": "☎️ +420 728 400 195\nTelegram: @Sibirska_Sauna",
        "sent": "✅ Rezervace odeslána!",
        "approved": "✅ Rezervace potvrzena!",
        "declined": "❌ Tento čas je obsazen."
    },

    "ua": {
        "welcome": "🔥 Ласкаво просимо до SIBIRSKÁ SAUNA\nLuxury відпочинок у Празі.\n\nОберіть мову:",
        "menu": "🔥 Головне меню:",
        "book": "📅 Надішліть заявку:\n\nДата:\nЧас:\nСкільки годин:\nГостей:\nІм’я:\nТелефон:",
        "prices": "💰 Баня 1500 Kč/год\n💆 Масаж 1400 Kč/год\n🔥 Пармайстер 1400 Kč/год\n🌿 Віник від 400 Kč",
        "services": "🧖 Баня\n💆 Масаж\n🔥 Пармайстер\n🌿 Віники",
        "food": "🍺 Пиво\n🍖 Шашлик\n🐟 Риба\n🦞 Раки",
        "vip": "⭐ VIP відпочинок:\nПар + масаж + приватність.",
        "address": "📍 Praha 6, Bubeneč\nSchwaigerova 29/4",
        "contact": "☎️ +420 728 400 195\nTelegram: @Sibirska_Sauna",
        "sent": "✅ Заявку надіслано!",
        "approved": "✅ Ваше бронювання підтверджено!",
        "declined": "❌ Цей час зайнятий."
    }
}

# ======================================
# KEYBOARDS
# ======================================

def lang_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")],
        [InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")],
        [InlineKeyboardButton(text="🇨🇿 Čeština", callback_data="lang_cz")],
        [InlineKeyboardButton(text="🇺🇦 Українська", callback_data="lang_ua")]
    ])

def menu_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📅 Бронь", callback_data="book")],
        [InlineKeyboardButton(text="💰 Цены", callback_data="prices")],
        [InlineKeyboardButton(text="🧖 Услуги", callback_data="services")],
        [InlineKeyboardButton(text="🍖 Меню", callback_data="food")],
        [InlineKeyboardButton(text="⭐ VIP", callback_data="vip")],
        [InlineKeyboardButton(text="📍 Адрес", callback_data="address")],
        [InlineKeyboardButton(text="☎️ Контакты", callback_data="contact")]
    ])

# ======================================
# HELPERS
# ======================================

def user_lang(user_id):
    return users_lang.get(str(user_id), "ru")

# ======================================
# START
# ======================================

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(TEXTS["ru"]["welcome"], reply_markup=lang_kb())

# ======================================
# LANGUAGE
# ======================================

@dp.callback_query(F.data.startswith("lang_"))
async def choose_lang(call: CallbackQuery):
    lang = call.data.split("_")[1]
    users_lang[str(call.from_user.id)] = lang
    save_lang()

    await call.message.answer(TEXTS[lang]["menu"], reply_markup=menu_kb())
    await call.answer()

# ======================================
# MENU
# ======================================

@dp.callback_query()
async def callbacks(call: CallbackQuery):
    lang = user_lang(call.from_user.id)
    data = call.data

    pages = {
        "book": "book",
        "prices": "prices",
        "services": "services",
        "food": "food",
        "vip": "vip",
        "address": "address",
        "contact": "contact"
    }

    if data in pages:
        await call.message.answer(TEXTS[lang][pages[data]])
        await call.answer()
        return

    if data.startswith("ok_"):
        uid = int(data.split("_")[1])
        client_lang = user_lang(uid)

        await bot.send_message(uid, TEXTS[client_lang]["approved"])
        await call.message.edit_reply_markup(reply_markup=None)
        await call.message.answer("✅ Клиент уведомлен")
        await call.answer()
        return

    if data.startswith("no_"):
        uid = int(data.split("_")[1])
        client_lang = user_lang(uid)

        await bot.send_message(uid, TEXTS[client_lang]["declined"])
        await call.message.edit_reply_markup(reply_markup=None)
        await call.message.answer("❌ Клиент уведомлен")
        await call.answer()
        return

# ======================================
# BOOKING
# ======================================

@dp.message()
async def booking(message: Message):
    if not message.text:
        return

    if message.text.startswith("/"):
        return

    lang = user_lang(message.from_user.id)
    username = message.from_user.username or "нет"

    admin_text = (
        f"🔥 НОВАЯ ЗАЯВКА\n\n"
        f"👤 {message.from_user.full_name}\n"
        f"📩 @{username}\n"
        f"🆔 {message.from_user.id}\n\n"
        f"{message.text}"
    )

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="✅ Подтвердить", callback_data=f"ok_{message.from_user.id}"),
            InlineKeyboardButton(text="❌ Отказать", callback_data=f"no_{message.from_user.id}")
        ]
    ])

    await bot.send_message(ADMIN_ID, admin_text, reply_markup=kb)
    await message.answer(TEXTS[lang]["sent"])

# ======================================
# MAIN
# ======================================

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
    asyncio.run(main())
