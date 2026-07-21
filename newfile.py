import telebot
from telebot import types

TOKEN = "8507151803:AAH-GRMroyQvJDlWW90cYk1-0VlAFqF0bDc"

bot = telebot.TeleBot(TOKEN)


# Asosiy menyu
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)

    smm = types.InlineKeyboardButton(
        "📱 SMM",
        url="https://t.me/Y5K8A7"
    )

    news = types.InlineKeyboardButton(
        "📰 Yangiliklar",
        url="https://t.me/google_todaynews"
    )

    trading = types.InlineKeyboardButton(
        "📈 Trading",
        url="https://t.me/AROpro_fx"
    )

    help_btn = types.InlineKeyboardButton(
        "❓ Yordam",
        url="https://t.me/amirr_khakimoff"
    )

    programming = types.InlineKeyboardButton(
        "💻 Programming",
        url="https://t.me/amirrprogramm"
    )

    profile = types.InlineKeyboardButton(
        "👤 Profil",
        url="https://t.me/Mister_amirr"
    )

    markup.add(smm, news)
    markup.add(trading, help_btn)
    markup.add(programming, profile)

    return markup


# /start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🌑 DARKCAMPER\n\n"
        "Kerakli bo‘limni tanlang:",
        reply_markup=main_menu()
    )


# Bot ishga tushishi
print("DARKCAMPER bot ishga tushdi!")
bot.infinity_polling()