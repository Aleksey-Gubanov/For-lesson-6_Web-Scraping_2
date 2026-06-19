import requests
from bs4 import BeautifulSoup
from datetime import datetime

# Константы
KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/all/'


def get_articles_list():
    """Получает список статей с главной страницы Хабра."""
    response = requests.get(URL)
    if response.status_code != 200:
        print(f"Ошибка при получении страницы. Код: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    return soup.find_all('article', class_='tm-articles-list__item')


def extract_article_info(article):
    """Извлекает информацию о статье из карточки на странице списка."""
    title_tag = article.find('a', class_='tm-title__link')
    if not title_tag:
        return None

    title = title_tag.text.strip()

    href = title_tag.get('href')
    if href and href.startswith('/'):
        href = 'https://habr.com' + href

    time_tag = article.find('time')
    if time_tag and time_tag.get('datetime'):
        datetime_str = time_tag.get('datetime')
        try:
            dt = datetime.fromisoformat(datetime_str.replace('Z', '+00:00'))
            publish_time = dt.strftime('%Y-%m-%d %H:%M:%S')
        except Exception:
            publish_time = datetime_str
    else:
        publish_time = "Дата не найдена"

    preview_text = article.get_text(strip=True).lower()

    return {
        'title': title,
        'href': href,
        'publish_time': publish_time,
        'preview_text': preview_text,
    }


def find_keywords_in_text(text, keywords):
    """Возвращает список найденных ключевых слов в тексте."""
    text_lower = text.lower()
    return [kw for kw in keywords if kw.lower() in text_lower]