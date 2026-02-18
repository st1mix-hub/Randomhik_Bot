from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import CommandHandler, Updater, CallbackContext

# ======== Настройки ========
TOKEN = "ТВОЙ_API_TOKEN"  # вставь сюда токен своего бота
WEB_APP_URL = "https://ТВОЙ_НИК.github.io/guess-number-game/"  # ссылка на твой HTML
# ===========================

# Команда /start
def start(update: Update, context: CallbackContext):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎮 Играть", web_app=WEB_APP_URL)]
    ])
    update.message.reply_text("Нажми кнопку, чтобы играть:", reply_markup=keyboard)

# ======== Запуск бота ========
def main():
    updater = Updater(TOKEN)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    
    print("Бот запущен. Нажми CTRL+C для остановки.")
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
