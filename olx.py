import requests
from bs4 import BeautifulSoup
import csv

# OLX search page for car covers
url = "https://www.olx.in/items/q-car-cover"
headers = {"User-Agent": "Mozilla/5.0"}
html = requests.get(url, headers=headers).text
soup = BeautifulSoup(html, "html.parser")

# Save results to CSV
with open("olx_car_covers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price"])

    for ad in soup.select("li.EIR5N"):
        title = ad.select_one("span.rui-2Cq9N")
        price = ad.select_one("span._89yzn")
        if title and price:
            writer.writerow([title.get_text(strip=True), price.get_text(strip=True)])

print(" Results saved in olx_car_covers.csv")
