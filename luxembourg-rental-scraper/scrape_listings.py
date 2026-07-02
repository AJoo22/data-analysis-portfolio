import requests
from bs4 import BeautifulSoup
import csv

# Base URL
BASE_URL = "https://www.athome.lu/srp/?tr=rent&price_max=1200&q=faee1a4a&loc=L2-luxembourg&ptypes=flat&page={}"

# Headers for web scraping
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

# Data storage
data = []

def scrape_page(page):
    """Scrapes a single page."""
    print(f"Scraping page {page}...")
    url = BASE_URL.format(page)
    response = requests.get(url, headers=HEADERS)
    
    if response.status_code != 200:
        print(f"Failed to fetch page {page}")
        return False

    soup = BeautifulSoup(response.text, 'html.parser')
    cards = soup.find_all('div', class_="property-card")

    if not cards:  # No more listings
        return False

    for card in cards:
        price = card.find(class_="font-semibold whitespace-nowrap")
        location = card.find(class_="property-card-immotype-location-city")
        surface = card.find(class_="item-surface")

        data.append({
            "Price": price.text.strip() if price else "N/A",
            "Location": location.text.strip() if location else "N/A",
            "Surface": surface.text.strip() if surface else "N/A"
        })

    return True

def scrape_all_pages():
    """Scrapes all pages until no more results."""
    page = 1
    while scrape_page(page):
        page += 1
    print(f"Scraping completed. Total pages: {page - 1}")

def save_to_csv(filename="luxembourg_properties.csv"):
    """Saves data to a CSV file."""
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=["Price", "Location", "Surface"])
        writer.writeheader()
        writer.writerows(data)
    print(f"Data saved to {filename}")

# Main execution
if __name__ == "__main__":
    scrape_all_pages()
    save_to_csv()

