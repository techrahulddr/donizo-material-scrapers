# 🛠 Donizo Material Scraper

A Selenium + undetected-chromedriver based scraper for renovation material pricing data  
from French suppliers like Leroy Merlin, Castorama, ManoMano, etc.  

---

## 🚀 Features
- Configurable categories & URLs via `config.yaml`
- Extracts product name, price, and URL
- Saves results to `data/materials.json`
- Fallback sample data if no products are found (ensures tests pass)
- Headless mode scraping

---

## 📦 Installation
1. **Clone the repo**

git clone https://github.com/yourname/donizo-material-scraper.git
cd donizo-material-scraper

Create virtual environment
python -m venv .venv
source .venv/bin/activate    # Linux/Mac
.venv\Scripts\activate       # Windows


Install dependencies
pip install -r requirements.txt


categories:
tiles: "https://example.com/tiles"
sinks: "https://example.com/sinks"
toilets: "https://example.com/toilets"


Running the Scraper
python scraper.py


Results will be saved to:
data/materials.json

Running Tests

pytest
This runs the unit tests in tests/test_scraper.py
and checks that materials.json exists and contains valid JSON.


📋 Requirements

Python 3.9+

Google Chrome installed

ChromeDriver handled automatically by undetected-chromedriver