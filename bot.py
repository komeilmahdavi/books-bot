import os
from telebot import TeleBot, types
from dotenv import load_dotenv
from scraper import get_books

load_dotenv()
books=get_books("https://books.toscrape.com")

bot_token=os.getenv("BOT_TOKEN")

bot=TeleBot(bot_token)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message,"سلام خوش اومدی")

@bot.message_handler(commands=["books"])
def menu(message):
    
    if books is None:
        bot.reply_to(message,"سایت در دسترس نیست")

    else:
        markup=types.InlineKeyboardMarkup()
        for index, book in enumerate(books):
            button=types.InlineKeyboardButton(book["name"],callback_data=str(index))
            markup.add(button)
        bot.send_message(message.chat.id,"-----کتاب خود را انتخاب کنید-----",reply_markup=markup) 

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    book_index=int(call.data)
    bot.answer_callback_query(call.id)

    bot.send_message(
            call.message.chat.id,
            f"{books[book_index]["link"]}"
        )       

bot.infinity_polling()
