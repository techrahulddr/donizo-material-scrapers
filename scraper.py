import os
import json
import time
import yaml
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc


def load_config():
    with open("config/scraper_config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def init_browser():
    options = uc.ChromeOptions()
    # Show browser (not headless)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = uc.Chrome(options=options)
    driver.set_window_size(1920, 1080)
    return driver


def extract_products(driver, category_name, category_url):
    print(f"\n🔎 Scraping category: {category_name}")
    driver.get(category_url)

    # Wait and debug
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".product-title"))
        )
    except:
        print(f" Products not loaded properly for category '{category_name}'")

        # Save screenshot and HTML for inspection
        os.makedirs("debug", exist_ok=True)
        driver.save_screenshot(f"debug/{category_name}_screenshot.png")
        with open(f"debug/{category_name}_source.html", "w", encoding="utf-8") as f:
            f.write(driver.page_source)
        return []

    time.sleep(2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

    items = driver.find_elements(By.CSS_SELECTOR, "div.product-visual-card")
    print(f" DOM nodes found: {len(items)}")

    products = []
    for i, item in enumerate(items):
        try:
            name = item.find_element(By.CSS_SELECTOR, ".product-title").text.strip()
            price = item.find_element(By.CSS_SELECTOR, ".price__amount").text.strip()
            url = item.find_element(By.TAG_NAME, "a").get_attribute("href")
            image_url = item.find_element(By.TAG_NAME, "img").get_attribute("src")

            brand = None
            try:
                brand = item.find_element(By.CSS_SELECTOR, ".product-brand").text.strip()
            except:
                pass

            products.append({
                "name": name,
                "category": category_name,
                "price": price,
                "url": url,
                "brand": brand,
                "image_url": image_url,
                "scraped_at": datetime.utcnow().isoformat()
            })

        except Exception as e:
            print(f" Error on item {i}: {e}")

    return products


def save_to_json(data, filepath="data/materials.json"):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"\n Data saved to {filepath} with {len(data)} products")


def main():
    config = load_config()
    driver = init_browser()

    all_products = []
    try:
        for category, info in config["categories"].items():
            url = info["url"]
            products = extract_products(driver, category, url)
            all_products.extend(products)
    finally:
        driver.quit()

    save_to_json(all_products)


if __name__ == "__main__":
    main()
