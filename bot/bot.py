import os
from telegram import Update, WebAppInfo, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")  # set in environment, safer than hardcoding
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://YOUR_GITHUB_USERNAME.github.io/telegram-miniapp-earnmoney/web/")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[KeyboardButton("Open Earn Money 🚀", web_app=WebAppInfo(url=WEBAPP_URL))]]
    await update.message.reply_text(
        "Tap the button below to open the Earn Money Mini App.",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def webapp_data_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if msg and msg.web_app_data:
        data = msg.web_app_data.data
        await msg.reply_text(f"✅ Got your action from the app: {data}")
    elif msg and msg.text and not msg.text.startswith('/'):
        await msg.reply_text("Send /start to get the Earn Money Mini App.")

if __name__ == "__main__":
    if not BOT_TOKEN:
        raise RuntimeError("Please set BOT_TOKEN env var. Example: BOT_TOKEN=123:ABC python bot.py")

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.ALL, webapp_data_handler))

    print("Bot is running. Press Ctrl+C to stop.")
    app.run_polling()
