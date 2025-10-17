from selenium.webdriver.common.by import By
from driver import driver


def main():
    driver.get("https://www.pixiv.net/en/artworks/114230404")
    elements = driver.find_elements(By.CSS_SELECTOR, "div")
    print(elements)
    print("Hello from manga-scraper!")


if __name__ == "__main__":
    main()
