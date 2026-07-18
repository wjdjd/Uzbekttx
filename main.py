import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from config import TELEGRAM_TOKEN
from xtts_pipeline import init_pipeline

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context):
    await update.message.reply_text('Salom! Dub bot ishga tushdi.')

async def dub(update: Update, context):
    text = ' '.join(context.args)
    await update.message.reply_text('Dub qilinmoqda...')
    # XTTS inference here
    await update.message.reply_voice(open('output.wav', 'rb'))

if __name__ == '__main__':
    init_pipeline()
    app = Application.builder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('dub', dub))
    app.run_polling()