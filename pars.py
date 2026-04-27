import requests
from bs4 import BeautifulSoup
def get_money(country):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    link = f"https://finance.kapital.kz/"
    response = requests.get(link, headers=headers, timeout=10).text

    soup = BeautifulSoup(response, "html.parser")
    block = soup.find("a", href = f"/currency/nbk/{country}-kzt" )

    valutes = block.find_all("div")[1]
    kurs = valutes.find("span")
    print(kurs.text)
get_money("usd")