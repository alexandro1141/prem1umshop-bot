import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from keep_alive import keep_alive

TOKEN = "8392743023:AAHjApwBpmoapx7NA3KW25iGmBITUvuOnDQ"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [['⭐ Telegram Stars', '👑 Telegram Premium'], ['💬 Поддержка']]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    await update.message.reply_html(
        f"🚀 <b>Добро пожаловать в PREM1UMSHOP!</b> {user.mention_html()}!\n\n"
        "🎯 <b>Покупай Telegram Stars и Telegram Premium по лучшим ценам!</b>\n\n"
        "<b>Выбери категорию:</b>",
        reply_markup=reply_markup
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == '⭐ Telegram Stars':
        await update.message.reply_text('⭐️ Telegram Stars - цены и описание скоро будут добавлены.')
    elif text == '👑 Telegram Premium':
        await update.message.reply_text('👑 Telegram Premium - информация будет обновлена.')
    elif text == '💬 Поддержка':
        await update.message.reply_text('Связаться с поддержкой: @PREM1UMSHOP')
    else:
        await update.message.reply_text('Используй кнопки ниже для навигации!')

def main():
    keep_alive()  # запускаем веб-сервер чтобы Replit не засыпал
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 PREM1UMSHOP бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
