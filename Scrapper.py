
import requests
from bs4 import BeautifulSoup
from database import CountryDatabaseManager

URL = "https://www.scrapethissite.com/pages/simple/"


def scrape_countries():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    country_elements = soup.select("div.country")

    countries = []

    for element in country_elements[:20]:
        name = element.select_one(".country-name")
        capital = element.select_one(".country-capital")
        population = element.select_one(".country-population")
        area = element.select_one(".country-area")

        if not all([name, capital, population, area]):
            continue

        country = {
            "country_name": name.get_text(strip=True),
            "capital": capital.get_text(strip=True),
            "population": int(
                population.get_text(strip=True).replace(",", "")
            ),
            "area": float(
                area.get_text(strip=True).replace(",", "")
            )
        }

        countries.append(country)

    return countries


if __name__ == "__main__":
    records = scrape_countries()

    db = CountryDatabaseManager()

    for country in records:
        db.create_country(**country)

    print(f"Successfully scraped {len(records)} countries.")

    for country in records:
        print(country)
