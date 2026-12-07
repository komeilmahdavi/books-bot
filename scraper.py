import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url="https://books.toscrape.com"


def get_soup(page_url):
    
    headers={
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
}   
    try :
        response=requests.get(
            page_url,
            headers=headers,
            timeout=15
        )
        response.raise_for_status()
    except requests.exceptions.RequestException:
        return None

    return BeautifulSoup(response.text,"html.parser")


def get_books(base_url):

    soup=get_soup(base_url)
    if soup is None:
        return None 
    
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


print(get_soup("https://www.geeksforgeeks.org/python/exception-handling-of-python-requests-module/"))