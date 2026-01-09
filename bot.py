
from telegram import Update
from telegram.ext import (
ApplicationBuilder,
MessageHandler,
filters,
ContextTypes
)
import os

TOKEN = os.getenv("BOT_TOKEN")

user_state = {}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
user_id = update.message.from_user.id
name = update.message.from_user.first_name or ""

if user_id not in user_state:
user_state[user_id] = "asked_need"
await update.message.reply_text(
f"Hallo {name} 👋\n\n"
"Danke für deine Nachricht!\n\n"
"👉 Wobei kann ich dir helfen?\n"
"• Beratung\n"
"• Support\n"
"• Sonstiges"
)
return

await update.message.reply_text(
"Vielen Dank 😊\n"
"Ich melde mich persönlich so schnell wie möglich bei dir."
)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
import asyncio

async def main():
await app.initialize()
await app.start()
await app.bot.initialize()
await asyncio.Event().wait()

if __name__ == "__main__":
asyncio.run(main())
