from habr_utils import get_articles_list, extract_article_info, find_keywords_in_text, KEYWORDS


def search_in_preview():
    """Базовая часть: поиск ключевых слов в preview статей."""
    articles = get_articles_list()
    if not articles:
        return

    for article in articles:
        info = extract_article_info(article)
        if not info:
            continue

        # Ищем ключевые слова в preview (заголовок + краткое описание + метаданные)
        found_keywords = find_keywords_in_text(info['preview_text'], KEYWORDS)

        if found_keywords:
            print(f"{info['publish_time']} – {info['title']} – {info['href']}")


if __name__ == '__main__':
    search_in_preview()