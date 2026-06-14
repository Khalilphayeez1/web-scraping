import requests
from bs4 import BeautifulSoup
import csv

url = "https://www.quotes.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")



with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author"])

    for q, a in zip(quotes, authors):
        writer.writerow([q.text, a.text])

print("Web scrapping done!!!")