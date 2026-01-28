import os, threading, subprocess, asyncio
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

# ---- Fix event loop (Render + Python 3.13) ----
asyncio.set_event_loop(asyncio.new_event_loop())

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
    app.run_polling(close_loop=False)

# ---- Web server (port 8080) ----
web = Flask(__name__)

@web.route("/")
def home():
    return "Bot is running"

# ---- Start ----
threading.Thread(target=start_bot, daemon=True).start()
web.run(host="0.0.0.0", port=8080)
