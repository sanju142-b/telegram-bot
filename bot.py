import asyncio
import requests

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

BOT_TOKEN = "8765834694:AAE3R0OsJ9rQST1IFErq3Z0EMGEJA69_7sc"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Bot Started!\n\n"
        "Commands:\n"
        "/num 9876543210\n"
        "/veh UP26R4005"
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 1:
        await update.message.reply_text("Usage: /num 9876543210")
        return

    number = context.args[0]

    number_url = f"https://find-my-digits-dash.lovable.app/api/search?num={number}"

    try:
        r = requests.get(number_url, timeout=10)

        msg = await update.message.reply_text(
            f"📱 Number Details:\n\n{r.text}"
        )

        await asyncio.sleep(60)
        await msg.delete()

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")


async def vehicle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 1:
        await update.message.reply_text("Usage: /veh UP26R4005")
        return

    vehicle_no = context.args[0].upper()

    vehicle_url = f"https://parivahan-x.paskhinpf9.workers.dev/?vehicle={vehicle_no}"

    try:
        r = requests.get(vehicle_url, timeout=10)

        msg = await update.message.reply_text(
            f"🚗 Vehicle Details:\n\n{r.text}"
        )

        await asyncio.sleep(60)
        await msg.delete()

    except Exception as e:
        await update.message.reply_text(f"Error: {e}")


app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("num", search))
app.add_handler(CommandHandler("veh", vehicle))

print("Bot Started Successfully...")
app.run_polling(drop_pending_updates=True)
