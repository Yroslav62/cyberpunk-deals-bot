import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👾 Вітаю у Кіберпанк-магазині!\n\n"
        "Я — бот для розпродажу цифрових товарів у стилі кіберпанку.\n"
        "Скоро тут з’являться лоти з Etsy 🔥"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Команди:\n"
        "/start — запуск\n"
        "/help — допомога\n"
    )

def main():
    if not TOKEN:
        raise ValueError("❌ BOT_TOKEN не встановлено")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("🤖 Бот запущений...")
    app.run_polling()

if __name__ == "__main__":
    main()
