from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
import subprocess, os

BLOCK = ["shutdown", "reboot", "poweroff", "init 0", "init 6", "rm -rf /"]

async def run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cmd = update.message.text.strip()
    if any(b in cmd for b in BLOCK):
        await update.message.reply_text("Blocked")
        return
    out = subprocess.getoutput(cmd)
    await update.message.reply_text(out[:4000] or "OK")

TOKEN = os.environ["BOT_TOKEN"]

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, run))
app.run_polling()
