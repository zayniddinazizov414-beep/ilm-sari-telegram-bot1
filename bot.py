
import os
import logging
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = os.getenv("9283013040:AAGU8traYfRt__RztsESzgnPreilqojQzrA")
bot = telebot.TeleBot(TOKEN)

PHOTO_URL = os.getenv("@bot.message_handler(commands=["start"])
def start(message):
    with open("logo.png", "rb") as photo:
        bot.send_photo(
            message.chat.id,
            photo,
            caption=WELCOME_TEXT,
            parse_mode="HTML",
            reply_markup=main_keyboard()
        )")

WELCOME_TEXT = """🎓 <b>ILM SARI | ZAYNIDDIN</b>

Assalomu alaykum! Ilm sari kanaliga xush kelibsiz!

Bu yerda siz:

📚 Xorijiy universitetlarga kirish imkoniyatlari;
📝 IELTS va SAT bo‘yicha foydali ma'lumotlar;
🏆 Grantlar va stipendiyalar;
🌍 Universitetlarga hujjat topshirish bo‘yicha yo‘riqnomalar;
💡 Ta'lim va rivojlanish haqidagi foydali tavsiyalarni topasiz.

Maqsadimiz — bilim olish va katta orzular sari intilishingizga yordam berish!"""

def main_keyboard():
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(
        InlineKeyboardButton(
            "📢 Telegram kanalga o'tish",
            url="https://t.me/zayniddin0408"
        ),
        InlineKeyboardButton(
            "▶️ YouTube kanal",
            url="https://www.youtube.com/@zayniddin15"
        ),
        InlineKeyboardButton(
            "ℹ️ Bot haqida",
            callback_data="about"
        )
    )
    return keyboard

@bot.message_handler(commands=["start"])
def start(message):
    if PHOTO_URL:
        bot.send_photo(
            message.chat.id,
            PHOTO_URL,
            caption=WELCOME_TEXT,
            parse_mode="HTML",
            reply_markup=main_keyboard()
        )
    else:
        bot.send_message(
            message.chat.id,
            WELCOME_TEXT,
            parse_mode="HTML",
            reply_markup=main_keyboard()
        )

@bot.callback_query_handler(func=lambda call: call.data == "about")
def about(call):
    bot.answer_callback_query(call.id)
    text = (
        "ℹ️ <b>BOT HAQIDA</b>\n\n"
        "Ushbu bot Ilm sari | Zayniddin loyihasining "
        "rasmiy yordamchi boti hisoblanadi.\n\n"
        "U kanal va YouTube sahifasi haqida ma'lumot beradi "
        "hamda kerakli havolalarga tezkor o'tish imkonini yaratadi."
    )
    bot.send_message(
        call.message.chat.id,
        text,
        parse_mode="HTML"
    )

if not TOKEN:
    raise RuntimeError("BOT_TOKEN sozlanmagan!")

logging.basicConfig(level=logging.INFO)
bot.infinity_polling()
