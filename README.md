# Books Bot 📚

A Telegram bot that scrapes [Books to Scrape](https://books.toscrape.com) and lets you browse its books with inline buttons. Pick a book and the bot replies with the cover photo, title, price and availability.

Built with Python, `pyTelegramBotAPI`, `requests` and `BeautifulSoup` as a learning project for Python, web scraping, Telegram bots and Git/GitHub workflow.

> [Books to Scrape](https://books.toscrape.com) is a sandbox website made for practicing web scraping. No real products are sold there.

---

## Features

- `/start` greets the user.
- `/books` fetches the first page of the book list and shows each book as an inline button.
- Tapping a book sends its **cover photo** with a caption containing the **title**, **price** and **availability**.
- Missing data is handled gracefully:
  - If the website is unreachable, the bot tells the user instead of crashing.
  - If a book has no image (or Telegram cannot load it), the bot sends the same details as plain text.
  - If a field such as the price is missing, the bot shows a placeholder instead of `None`.
  - If a button is outdated or invalid, the bot asks the user to send `/books` again.
- On startup the bot checks the token: a missing token, an invalid token and a connection problem each print a clear error message.

---

## Project structure

```
books-bot/
├── bot.py              # Telegram bot: handlers for /start, /books and button clicks
├── scraper.py          # Scraper: functions that fetch data from the website
├── requirements.txt    # Python dependencies
├── .gitignore          # Files Git must ignore (.env, .venv/, __pycache__/ ...)
├── .env                # Your bot token (NOT in the repository, you create it)
└── README.md           # This file
```

The code is split into two parts on purpose:

- **`scraper.py`** is the "brain". It knows how to talk to the website and returns plain Python data.
- **`bot.py`** is the "waiter". It talks to Telegram users and asks the scraper for data.

If you ever want to scrape a different website, only `scraper.py` needs to change.

### Scraper functions

| Function | Input | Output |
|---|---|---|
| `get_soup(page_url)` | a page URL | a `BeautifulSoup` object, or `None` if the request fails |
| `get_books(base_url)` | the listing page URL | a list of `{"name": ..., "link": ...}` dictionaries, or `None` |
| `get_book_details(book_url)` | the URL of one book | a dictionary with `name`, `price`, `availability` and `image_url`, or `None` |

All three return `None` when something goes wrong, so the bot can decide what to tell the user.

---

## Requirements

- Python 3 (check your version with `python --version` and note it here: 3.12.3)
- A Telegram account
- A bot token from [@BotFather](https://t.me/BotFather)

Dependencies (installed from `requirements.txt`):

| Package | Used for |
|---|---|
| `pyTelegramBotAPI` | Telegram bot framework (imported as `telebot`) |
| `python-dotenv` | Reading the token from the `.env` file |
| `requests` | Sending HTTP requests to the website |
| `beautifulsoup4` | Parsing the HTML pages |

> Note: the install name is `pyTelegramBotAPI`, but in code you write `import telebot`.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/komeilmahdavi/books-bot.git
cd books-bot
```

### 2. Create and activate a virtual environment

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration: the bot token

1. Open Telegram and start a chat with [@BotFather](https://t.me/BotFather).
2. Send `/newbot` and follow the questions (a display name, then a username ending in `bot`).
3. BotFather replies with your **token**.
4. In the project folder, create a file named `.env` with exactly one line:

```
BOT_TOKEN=your_token_here
```

Rules for the `.env` file:

- No spaces around `=`.
- No quotation marks around the token.
- Never commit this file. It is already listed in `.gitignore`.

### Token security

- Anyone who has your token can control your bot.
- Never paste the token into the code, an issue, a chat or a screenshot.
- If the token is ever exposed, send `/revoke` to BotFather to invalidate it and get a new one. Deleting a repository does **not** make a leaked token safe.

---

## Running the bot

```bash
python bot.py
```

If everything is configured correctly, you will see:

```
Bot connected successfully!
```

Now open your bot in Telegram and send `/start`, then `/books`. Stop the bot with `Ctrl+C`.

### Startup error messages

| Message | Meaning |
|---|---|
| `Error: BOT_TOKEN is not set!` | The `.env` file is missing, or `BOT_TOKEN` is empty |
| `Error: Invalid bot token!` | Telegram rejected the token (error 401). Check for typos |
| `Error: Unable to connect to Telegram!` | Network problem. Check your internet connection or VPN |
| `Telegram API Error: ...` | Another error returned by the Telegram API |
| `Unexpected Error: ...` | Anything else |

---

## Usage

| Command / action | What happens |
|---|---|
| `/start` | The bot sends a welcome message |
| `/books` | The bot fetches the book list and shows one button per book |
| Tap a book button | The bot sends the cover photo with title, price and availability |

### How it works

1. `/books` calls `get_books()`, stores the result in a list and builds one inline button per book. The `callback_data` of each button is the book's **index** in that list, because Telegram limits `callback_data` to 64 bytes and URLs are too long.
2. When a button is tapped, Telegram sends a callback with that index.
3. The bot converts the index to a number, finds the book in the list, and calls `get_book_details()` with its link.
4. The bot sends the photo and caption, or a text-only message if there is no usable image.

---

## Testing the scraper

`scraper.py` has a small test section at the bottom (under `if __name__ == "__main__":`). It calls every function once with a valid URL and once with an invalid URL, and prints the results.

```bash
python scraper.py
```

Expected results:

- Valid URLs: a soup object, a list of books, and a dictionary with book details.
- Invalid URLs: `None`.

This section runs only when the file is executed directly, not when `bot.py` imports it.

---

## Known limitations

- Only the **first page** of the site (20 books) is shown. There is no pagination yet.
- The book list is stored in one **shared variable**. If two users send `/books` at nearly the same time, the second list replaces the first, and the first user's buttons may point to different books.
- The bot uses **synchronous polling**. While one request waits for the website, other users wait too.
- The bot runs only while `python bot.py` is running on your computer.
- The list is fetched on every `/books`, so it is always fresh but a little slower.

---

## Git workflow used in this project

This repository was built step by step as a Git practice project:

- Every feature was developed on its own branch (for example `feature/scraper-functions`, `feature/start-command`, `feature/book-list`, `feature/book-details`) with small commits and meaningful messages.
- Most features were merged into `main` through Pull Requests.
- One mistake was made on purpose and undone with `git revert`, to practice undoing pushed changes safely.
- The bot token was kept in `.env` and ignored with `.gitignore` from the very first push. The commit history was checked to make sure the token was never committed.

---

## Ideas for the next steps

- Pagination with "Next" and "Previous" buttons
- Search for a book by title
- Simple caching, so the website is not requested on every click
- Per-user book lists instead of one shared list
- An async library and an async HTTP client for many simultaneous users

---

## Author

**Komeil Mahdavi**: [github.com/komeilmahdavi](https://github.com/komeilmahdavi)