import os
from telebot import TeleBot, types
from dotenv import load_dotenv
from scraper import get_books , get_book_details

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
    url_book=books[book_index]["link"]
    book_details=get_book_details(url_book)
    if book_details is None:
        bot.send_message(call.message.chat.id,"سایت در دسترس نیست")
    else:

        bot.send_message(
        call.message.chat.id,
f"نام کتاب: {book_details['name']}\nقیمت کتاب: {book_details['price']}\nموجودی کتاب: {book_details['availability']}\nلینک تصویر کتاب: {book_details['image_url']}")
        

bot.infinity_polling()
