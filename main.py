import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
URL = 'https://habr.com/ru/articles/'

response = requests.get(URL)
soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')

for article in articles:
    # 1. Ищем заголовок. Если его нет - это не статья, пропускаем.
    title_element = article.find('a', class_='tm-title__link')
    if not title_element:
        continue

    # 2. Ищем хабы (теги). Они тоже содержат важные ключевые слова.
    hubs_element = article.find(class_='tm-publication-hubs__container')
    if hubs_element:
        hubs_text = hubs_element.text
    else:
        hubs_text = ''

    # 3. Ищем текст анонса (превью).
    preview_element = article.find(class_='article-formatted-body')
    if preview_element:
        preview_text = preview_element.text
    else:
        preview_text = ''

    # 4. Объединяем весь найденный текст в одну строку для поиска.
    # Приводим к нижнему регистру, чтобы поиск был нечувствителен к регистру.
    full_text_for_search = (title_element.text + ' ' + hubs_text + ' ' + preview_text).lower()

    # 5. Ищем ключевые слова в этой общей строке.
    for keyword in KEYWORDS:
        if keyword.lower() in full_text_for_search:
            # Если нашли, извлекаем дату и ссылку.
            date = article.find('time').text
            link = "https://habr.com" + title_element['href']

            # Выводим результат и прекращаем поиск по этой статье.
            print(f"{date} – {title_element.text} – {link}")
            break