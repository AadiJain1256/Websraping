import requests
from bs4 import BeautifulSoup
import schedule
import time
import csv
from database import insert_quote

def run_scraper():
    print("Monthly scraper started")
    base_url = "https://quotes.toscrape.com/page/"
    page = 1
    quotes = []


    while True:
        page_url = base_url + str(page)
        response = requests.get(page_url)
        soup = BeautifulSoup(response.text, "html.parser")

        quote_blocks = soup.find_all("div", class_="quote")

        # stopping condition
        if not quote_blocks:
            break


        for block in quote_blocks:
            text = block.find("span", class_="text").text.strip()
            author = block.find("small", class_="author").text.strip()
            tags = [tag.text.strip() for tag in block.find_all("a", class_="tag")]

            quotes.append({
                "text": text,
                "author": author,
                "tags": ", ".join(tags)
            })

        page += 1

    # write to CSV
    with open("quotes.db", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        writer.writerows(quotes)

    print("All quotes successfully saved to quotes.db")
    print("Monthly scraper finished")
schedule.every(10).seconds.do(run_scraper)
while True:
    schedule.run_pending()
    time.sleep(10)