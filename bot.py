import asyncio
import requests
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

# BotFather nundi vachina mee token ikkada paste cheyyandi
BOT_TOKEN =  "8765834694:AAE3R0OsJ9rQST1IFErq3Z0EMGEJA69_7sc"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot ready 🚀"
    )

# /num command
async def num(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 1:
        await update.message.reply_text(
            "Usage:\n/num 9999999991"
        )
        return

    number = context.args[0]

    url = f"https://find-my-digits-dash.lovable.app/api/search?num={number}"

    try:
        r = requests.get(url, timeout=15)

        if r.status_code == 200:
            msg = await update.message.reply_text(r.text)
            await asyncio.sleep(60)
            await msg.delete()
        else:
            await update.message.reply_text("No data found.")

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("num", num))

    print("Bot started...")

    app.run_polling(drop_pending_updates=True)

if  __name__ == "__main__":
    main()