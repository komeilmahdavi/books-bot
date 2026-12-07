import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url="https://books.toscrape.com"


headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}
try:
    respons=requests.get(url,headers=headers,timeout=15)
    respons.raise_for_status()
except requests.exceptions.MissingSchema:
    print("Error: URL must start with http:// or https://")
    raise SystemExit
except requests.exceptions.ConnectionError:
    print("Error: could not connect. Check your internet or the URL.")
    raise SystemExit
except requests.exceptions.Timeout:
    print("Error: the website took too long to respond.")
    raise SystemExit
except requests.exceptions.HTTPError as error:
    print(f"Error: bad response from server ({error}).")
    raise SystemExit

soup = BeautifulSoup(respons.text, "html.parser")

def get_books(soup):
    books=[]
    for book in soup.select("article.product_pod"):

        a = book.select_one("h3 a")

        name = a["title"]
        link = a["href"]

        full_link=urljoin(url,link)

        books.append({
            "name": name,
            "link": full_link
        })
    return books

books=get_books(soup)
for i in range(3):
    print(books)