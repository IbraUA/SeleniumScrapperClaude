from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.common import NoSuchElementException
import time
import pandas as pd

driver = Chrome()
driver.get('https://books.toscrape.com/')
time.sleep(2)

books = []
while True:
    fetch_cards = driver.find_elements(By.CSS_SELECTOR, 'article.product_pod')
    current_tab = driver.current_window_handle
    for card in fetch_cards:
        title_books = card.find_element(By.CSS_SELECTOR, 'p.star-rating + h3 > a').get_attribute('title')
        book_price = card.find_element(By.CSS_SELECTOR, 'p.price_color').text
        book_rating = card.find_element(By.CSS_SELECTOR, 'p.star-rating').get_attribute('class').split()[1]
        # print(f"Назва книги: {title_books}, Ціна книги: {book_price}, Рейтинг книги: {book_rating}")

        books.append({
            'title': title_books,
            'price': book_price,
            'rating': book_rating
        })



    try:
        driver.find_element(By.CSS_SELECTOR, 'ul.pager li.next a').click()
    except NoSuchElementException:
        break

df = pd.DataFrame(books)
df.to_csv('books_from_scrapper.csv', index=False)
driver.quit()
