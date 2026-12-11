from bs4 import BeautifulSoup
import requests
import csv

URL = "https://www.allrecipes.com/"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "image/avif,image/webp,*/*;q=0.8"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Sec-Fetch-User": "?1",
}

response = requests.get(URL, headers=headers)

soup = BeautifulSoup(response.text, "html5lib")

# scrape each recipe for title, description, link, and if possible date

recipes_tags = soup.body.select(selector='.mntl-document-card')
recipes_lists = []

for recipe in recipes_tags:
    # date = ''
    # description = recipe.select_one('')
    title = recipe.select_one(selector='.card__title-text').get_text()
    href_link = recipe.get('href') or ''

    if len(href_link): recipes_lists.append({'title': title, 'link': href_link})

with open('recipes.csv', newline='', mode='a+') as file:
    writer = csv.DictWriter(f=file, fieldnames=['title', 'link'])
    writer.writeheader()
    writer.writerows(recipes_lists)