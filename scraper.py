import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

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

        full_link=urljoin(base_url,link)

        books.append({
            "name": name,
            "link": full_link
        })
    return books

def get_book_details(book_url):

    soup=get_soup(book_url)
    if soup is None:
        return None
    
    product1 = soup.find("div", class_="product_main")

    if product1 is None:
        return None


    name_tag = product1.find("h1")
    book_name = name_tag.get_text(strip=True) if name_tag else None

    price_tag=product1.find("p",class_="price_color")
    book_price=price_tag.get_text(strip=True) if price_tag else None

    availability_tag=product1.find("p", class_="instock")
    availability=availability_tag.get_text(strip=True) if availability_tag else None

    gallery=soup.find("div",class_="item")
    image=gallery.find("img") if gallery else None
    src = image.get("src") if image else None
    image_url=urljoin(book_url,src) if src else None   

    book_details={
        "name": book_name,
        "price": book_price,
        "availability": availability,
        "image_url": image_url
    }
    return book_details

if __name__=="__main__":
    print(get_book_details("https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"))
    print(get_book_details("htt:/oks.toscrape.com/catlogue/a-light-in-the-attic_000/index.html"))
    print("="*40)
    print(get_books("https://books.toscrape.com/"))
    print(get_books("httsps://books.toscrape.codm/"))
    print("="*40)
    print(get_soup("https://books.toscrape.com/"))
    print(get_soup("https://books.toscrape.com/lsm,d"))