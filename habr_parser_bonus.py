import requests
import time
from bs4 import BeautifulSoup

from habr_utils import get_articles_list, extract_article_info, find_keywords_in_text, KEYWORDS


def get_full_article_text(url):
    """Загружает и извлекает полный текст статьи по URL."""
    try:
        response = requests.get(url)
        if response.status_code != 200:
            return None

        soup = BeautifulSoup(response.text, 'html.parser')
        content_div = soup.find('div', class_='article-formatted-body')

        if content_div:
            return content_div.get_text(strip=True).lower()
        return None
    except Exception as e:
        print(f"Ошибка при загрузке {url}: {e}")
        return None


def search_in_preview_and_full_text():
    """Бонусная часть: поиск в preview + поиск в полном тексте для остальных статей."""
    articles = get_articles_list()
    if not articles:
        return

    found_urls = set()

    # Базовая часть: поиск по preview
    for article in articles:
        info = extract_article_info(article)
        if not info:
            continue

        found_keywords = find_keywords_in_text(info['preview_text'], KEYWORDS)

        if found_keywords:
            print(f"{info['publish_time']} – {info['title']} – {info['href']}")
            found_urls.add(info['href'])

    # Бонусная часть: поиск в полном тексте для статей, не найденных в preview
    for article in articles:
        info = extract_article_info(article)
        if not info or info['href'] in found_urls:
            continue

        full_text = get_full_article_text(info['href'])
        if full_text:
            found_keywords = find_keywords_in_text(full_text, KEYWORDS)

            if found_keywords:
                print(f"{info['publish_time']} – {info['title']} – {info['href']}")

        # Пауза для этичного скрапинга
        time.sleep(0.5)


if __name__ == '__main__':
    search_in_preview_and_full_text()