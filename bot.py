import os, threading, subprocess
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# ---- Telegram bot ----
BLOCK = ["shutdown", "reboot", "poweroff", "init 0", "init 6", "rm -rf /"]

async def run(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cmd = update.message.text.strip()
    if any(b in cmd for b in BLOCK):
        await update.message.reply_text("Blocked")
        return
    out = subprocess.getoutput(cmd)
    await update.message.reply_text(out[:4000] or "OK")

def start_bot():
    app = ApplicationBuilder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, run))
    app.run_polling()

# ---- Web server ----
web = Flask(__name__)

@web.route("/")
def home():
    return "🤖 Bot is running"

def start_web():
    web.run(host="0.0.0.0", port=8080)

# ---- Start both ----
threading.Thread(target=start_bot, daemon=True).start()
start_web()
