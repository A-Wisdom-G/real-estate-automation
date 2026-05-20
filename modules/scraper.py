import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

def scrape_example():
    url = "https://example.com"
    response = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    return {
        "title": soup.title.text,
        "price": "N/A",
        "location": "N/A",
        "link": url
    }