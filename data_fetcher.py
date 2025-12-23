import requests
from bs4 import BeautifulSoup

def fetch_sector_news(sector: str):
    query = f"India {sector} sector market news"
    url = f"https://duckduckgo.com/html/?q={query}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []
    for result in soup.select(".result__a")[:5]:
        headlines.append(result.get_text())

    return {
        "sector": sector,
        "headlines": headlines
    }
