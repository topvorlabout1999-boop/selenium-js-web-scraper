import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


URL = "https://quotes.toscrape.com/js/"


def create_driver():
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    return driver


def scrape_quotes():
    driver = create_driver()
    quotes_data = []

    try:
        driver.get(URL)

        wait = WebDriverWait(driver, 10)

        quote_boxes = wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".quote"))
        )

        for box in quote_boxes:
            quote = box.find_element(By.CSS_SELECTOR, ".text").text
            author = box.find_element(By.CSS_SELECTOR, ".author").text

            tags_elements = box.find_elements(By.CSS_SELECTOR, ".tag")
            tags = [tag.text for tag in tags_elements]

            quotes_data.append({
                "quote": quote,
                "author": author,
                "tags": ", ".join(tags)
            })

    finally:
        driver.quit()

    return quotes_data


def save_to_csv(data, filename="selenium_quotes.csv"):
    with open(filename, "w", newline="", encoding="utf-8-sig") as file:
        fieldnames = ["quote", "author", "tags"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)

    print(f"Saved {len(data)} records to {filename}")


def main():
    data = scrape_quotes()
    save_to_csv(data)


if __name__ == "__main__":
    main()