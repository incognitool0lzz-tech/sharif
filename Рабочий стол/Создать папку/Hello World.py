import requests
from bs4 import BeautifulSoup
from collections import Counter
import re

url = "https://python.org" 

try:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    # 1. Получаем чистый текст
    raw_text = soup.get_text().lower() # Переводим в нижний регистр для точности
    
    # 2. Оставляем только слова (убираем знаки препинания через регулярные выражения)
    words = re.findall(r'\b\w+\b', raw_text)
    
    # 3. Считаем количество каждого слова
    word_counts = Counter(words)
    
    # 4. Сортируем: берем самые популярные (например, топ-50)
    most_common = word_counts.most_common(50)

    print(f"Анализ завершен. Найдено {len(words)} слов.")

    # 5. Сохраняем результат в файл
    with open("site_text.txt", "w", encoding="utf-8") as file:
        file.write(f"РЕЙТИНГ СЛОВ ДЛЯ: {url}\n")
        file.write(f"Всего слов: {len(words)}\n")
        file.write("-" * 30 + "\n")
        
        for word, count in most_common:
            file.write(f"{word}: {count}\n")

    print("Рейтинг слов сохранен в site_text.txt")

except Exception as e:
    print(f"Ошибка: {e}")
