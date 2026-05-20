import requests # библиотека для отправки HTTP-запросов. Она скачивает страницу.
from bs4 import BeautifulSoup #парсер HTML. Она превращает грязный HTML в удобные объекты, которые можно искать.
import pandas as pd # Библиотека для работы с данными
from urllib.parse import urljoin

url = "https://books.toscrape.com/"

response = requests.get(url) #requests.get(url) отправляет GET-запрос на сервер. Сервер возвращает ответ, который сохраняется в переменную response. В response.text лежит весь HTML-код страницы.
if response.status_code != 200:
    print("Ошибка загрузки!")
    exit()  
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

data_for_csv = []

for book in books:

    rating_div = book.find("p", class_="star-rating")
    if rating_div:
        # Получаем все классы этого div
        classes = rating_div.get("class", [])
        rating_word = classes[1] if len(classes) > 1 else "Unknown"
        rating_map = {"One": 1,
                      "Two": 2,
                      "Three": 3,
                      "Four": 4,
                      "Five": 5,}
        rating = rating_map.get(rating_word, 0)
    else:
        rating = "Нет рейтинга"

    # Название: берём из alt у картинки
    img = book.find("img")
    title = img["alt"] if img else "Нет названия"
    
    price_tag = book.find("p", class_="price_color")
    price = price_tag.text if price_tag else "Нет цены"

    link_tag = book.find("a")
    relative_link = link_tag["href"] if link_tag else ""
    link = urljoin(url, relative_link) if relative_link else "Нет ссылки"

    data_for_csv.append({
        "Название": title, 
        "Цена": price, 
        "Рейтинг": rating, 
        "Ссылка": link 
        }) 
    
df = pd.DataFrame(data_for_csv)
df.to_csv("parsing_result.csv", index=False, encoding="utf-8-sig")
print(f"Готово! Сохранено {len(data_for_csv)} книг в файл parsing_result.csv")
    