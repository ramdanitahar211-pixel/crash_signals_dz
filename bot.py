

import os
import threading
import telebot
from flask import Flask

# Telegram Bot Token
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TOKEN:
    raise RuntimeError("TELEGRAM_BOT_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route("/")
def home():
    return "Crash Signals DZ is running!"

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🚀 مرحبا بك في Crash Signals DZ\n\n"
        "🤖 بوت متابعة لعبة Crash\n"
        "📊 معلومات وإحصائيات توضيحية\n\n"
        "الأوامر:\n"
        "/signal - معلومات حول الإشارات\n"
        "/help - المساعدة\n\n"
        "⚠️ لا توجد إشارات تضمن نتائج اللعبة."
    )

@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(
        message,
        "📌 Crash Signals DZ\n\n"
        "/start - تشغيل البوت\n"
        "/signal - عرض معلومات الإشارات\n"
        "/help - المساعدة"
    )

@bot.message_handler(commands=["signal"])
def signal(message):
    bot.reply_to(
        message,
        "📊 Crash Signals DZ\n\n"
        "لا يمكن التنبؤ الموثوق بمضاعف الجولة القادمة.\n"
        "راقب النتائج السابقة لأغراض الإحصاء فقط.\n\n"
        "⚠️ لا تعتبر هذه المعلومات توصية للمراهنة."
    )

def run_bot():
    bot.infinity_polling()

if __name__ == "__main__":
    threading.Thread(target=run_bot, daemon=True).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
