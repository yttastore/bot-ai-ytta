import requests, threading
from flask import Flask
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "9083460096:AAG3GeL6XQ7bFfcyUmLgy4mwwmVOLyoTagU"

app_web = Flask(__name__)
@app_web.route('/')
def home(): return "Bot Ytta AI Online!"
threading.Thread(target=lambda: app_web.run(host='0.0.0.0', port=10000)).start()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Halo! Aku Ytta AI, ajak aku ngobrol apa aja ya!")

async def ngobrol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    pesan = update.message.text
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")
    try:
        prompt = f"Kamu adalah Ytta, bot AI santai bahasa Indonesia tongkrongan, jawab singkat lucu. User bilang: {pesan}"
        r = requests.get(f"https://text.pollinations.ai/{requests.utils.quote(prompt)}", timeout=60)
        await update.message.reply_text(r.text)
    except:
        await update.message.reply_text("Waduh otakku lagi lemot, coba lagi ya")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ngobrol))
print("Bot jalan...")
app.run_polling()
