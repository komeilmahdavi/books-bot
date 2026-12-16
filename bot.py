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
    bot.answer_callback_query(call.id)

    try:
        book_index = int(call.data)
    except (TypeError, ValueError):
        bot.send_message(call.message.chat.id, "انتخاب نامعتبر است.")
        return

    if books is None or not 0 <= book_index < len(books):
        bot.send_message(call.message.chat.id, "این کتاب در لیست موجود نیست.")
        return

    book = books[book_index]
    if not isinstance(book, dict) or "link" not in book:
        bot.send_message(call.message.chat.id, "این کتاب در لیست موجود نیست.")
        return

    book_details = get_book_details(book["link"])
    required_keys = ("name", "price", "availability", "image_url")
    if not isinstance(book_details, dict):
        bot.send_message(call.message.chat.id, "سایت در دسترس نیست")
        return

    if any(key not in book_details for key in required_keys):
        bot.send_message(call.message.chat.id, "جزئیات این کتاب ناقص است.")
        return

    name = book_details["name"]
    price = book_details["price"]
    availability = book_details["availability"]
    image_url = book_details["image_url"]

    bot.send_message(
        call.message.chat.id,
        (
            f"نام کتاب: {name}\n"
            f"قیمت کتاب: {price}\n"
            f"موجودی کتاب: {availability}\n"
            f"لینک تصویر کتاب: {image_url}"
        ),
    )
        

bot.infinity_polling()
