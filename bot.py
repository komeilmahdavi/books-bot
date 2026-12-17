import os
import sys
from telebot import TeleBot, types
from telebot.apihelper import ApiTelegramException
from dotenv import load_dotenv
from scraper import get_books , get_book_details
from requests.exceptions import RequestException

load_dotenv()

BOOK_URL = "https://books.toscrape.com"
books = None 

bot_token=os.getenv("BOT_TOKE")

if bot_token is None:
    print("Error: BOT_TOKEN is not set!")
    sys.exit(1)

try:
    bot=TeleBot(bot_token)
    bot.get_me()
except ApiTelegramException as a :
    if a.error_code == 401:
        print("Error: Invalid bot token!")
    else:
        print(f"Telegram API Error: {a}")
    sys.exit(1)
except Exception as a:
    print(f"Unexpected Error: {a}")
    sys.exit(1)

print("Bot connected successfully!")

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message,"سلام خوش اومدی")

@bot.message_handler(commands=["books"])
def menu(message):
    global books
    books = get_books(BOOK_URL)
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

    book_details = get_book_details(book["link"])
    if book_details is None :
        bot.send_message(call.message.chat.id, "این کتاب در دسترس نیست.")
        return
    
    name = book_details["name"]
    price = book_details["price"]
    availability = book_details["availability"]
    image_url = book_details["image_url"]

    if image_url is None:
        bot.send_message(
        call.message.chat.id,
        (
            f"نام کتاب: {name}\n"
            f"قیمت کتاب: {price}\n"
            f"موجودی کتاب: {availability}\n"
        ),
    )        
    else:
        bot.send_photo(
            call.message.chat.id,
            photo = image_url,
            caption=(
                f"📚 نام کتاب: {name}\n"
                f"💰 قیمت کتاب: {price}\n"
                f"📦 موجودی کتاب: {availability}"
            )
            
        )
            

bot.infinity_polling()
    