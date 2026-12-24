
import os
import logging
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# BOT TOKEN
TOKEN = os.getenv("9283013040:AAGU8traYfRt__RztsESzgnPreilqojQzrA")

if not TOKEN:
    raise RuntimeError("BOT_TOKEN sozlanmagan!")

# BOTNI ISHGA TUSHIRISH
bot = telebot.TeleBot(TOKEN)

# LOGOTIP FAYLI
PHOTO_PATH = "file_000000003e9c82108d9a285409854998.png"

# BOSHLANG'ICH SAHIFA MATNI
WELCOME_TEXT = """
🎓 <b>ILM SARI | ZAYNIDDIN</b>

Assalomu alaykum! Ilm sari kanaliga xush kelibsiz!

<b>Bu yerda siz:</b>

📚 Xorijiy universitetlarga kirish imkoniyatlari;
📝 IELTS va SAT bo‘yicha foydali ma'lumotlar;
🏆 Grantlar va stipendiyalar;
🌍 Universitetlarga hujjat topshirish bo‘yicha yo‘riqnomalar;
💡 Ta'lim va rivojlanish haqidagi foydali tavsiyalarni topasiz.

Maqsadimiz — bilim olish va katta orzular sari intilishingizga yordam berish!
"""

# INLINE TUGMALAR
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


# START BUYRUG'I
@bot.message_handler(commands=["start"])
def start(message):
    try:
        with open(PHOTO_PATH, "rb") as photo:
            bot.send_photo(
                message.chat.id,
                photo,
                caption=WELCOME_TEXT,
                parse_mode="HTML",
                reply_markup=main_keyboard()
            )

    except FileNotFoundError:
        bot.send_message(
            message.chat.id,
            "Logotip fayli topilmadi. Administrator bilan bog'laning."
        )

    except Exception:
        logging.exception("Start buyrug'ida xatolik yuz berdi.")
        bot.send_message(
            message.chat.id,
            "Xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring."
        )


# BOT HAQIDA TUGMASI
@bot.callback_query_handler(func=lambda call: call.data == "about")
def about(call):
    bot.answer_callback_query(call.id)

    text = """
ℹ️ <b>BOT HAQIDA</b>

Ushbu bot Ilm sari | Zayniddin loyihasining rasmiy yordamchi boti hisoblanadi.

U foydalanuvchilarga Telegram kanal va YouTube sahifasi haqida ma'lumot beradi hamda kerakli havolalarga tezkor o'tish imkonini yaratadi.
"""

    bot.send_message(
        call.message.chat.id,
        text,
        parse_mode="HTML"
    )


# BOTNI ISHGA TUSHIRISH
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    print("Ilm sari bot ishga tushdi!")
    bot.infinity_polling(skip_pending=True)
