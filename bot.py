import os
import telebot
from dotenv import load_dotenv

load_dotenv()
bot_token=os.getenv("BOT_TOKEN")

bot=telebot.TeleBot(bot_token)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message,"سلام خوش اومدی")

bot.infinity_polling()