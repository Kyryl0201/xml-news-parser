import requests
import xml.etree.ElementTree as ET

URL = "https://scipost.org/atom/publications/comp-ai"

response = requests.get(URL)

root = ET.fromstring(response.text)

ns = {"atom": "http://www.w3.org/2005/Atom"}

entries = root.findall("atom:entry", ns)

with open("news.txt", "w", encoding="utf-8") as file:
    for i, entry in enumerate(entries, 1):

        title = entry.find("atom:title", ns)

        summary = entry.find("atom:summary", ns)

        link = "Нет ссылки"
        for l in entry.findall("atom:link", ns):
            href = l.attrib.get("href")
            if href:
                link = href
                break

        title_text = title.text.strip() if title is not None else "Без заголовка"
        text = summary.text.strip() if summary is not None and summary.text else "Нет текста"

        file.write(f"Новость {i}\n")
        file.write(f"Заголовок: {title_text}\n")
        file.write(f"Ссылка: {link}\n")
        file.write(f"Текст: {text}\n")
        file.write("-" * 50 + "\n")

print("Новости сохранены в файл news.txt")