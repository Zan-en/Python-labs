import re
import requests
from bs4 import BeautifulSoup
from collections import Counter

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

URLS = [
    "https://afisha.me/film/odisseya_103278/",
]


def parse_price(price_text):
    if not price_text:
        return None
    price_text = price_text.replace(",", ".")
    match = re.search(r"\d+(?:\.\d+)?", price_text)
    if match:
        return float(match.group(0))
    return None


def parse_film_page(url):
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    title_tag = soup.find("h1", id="event-name")
    title = title_tag.get_text(strip=True) if title_tag else "Не указано"

    age_rating = "Не указано"
    tag_block = soup.select_one(".event-tag-i")
    if tag_block:
        for tag in tag_block.select("a.tag"):
            text = tag.get_text(strip=True)
            if re.fullmatch(r"\d+\+", text):
                age_rating = text
                break

    events = []
    for day_block in soup.select("#schedule-table .b-afisha-event"):
        date_tag = day_block.select_one(".a-event-header .header__link")
        date_str = date_tag.get_text(strip=True) if date_tag else "Не указана"

        for place_block in day_block.select(".a-event-item"):
            place_tag = place_block.select_one(
                ".item-header-i .header__link span[itemprop='name']"
            )
            place = place_tag.get_text(strip=True) if place_tag else "Не указано"

            for session_li in place_block.select("ul.b-shedule__list li.shedule__li"):
                link = session_li.find("a")
                if not link:
                    continue

                time_str = link.find(string=True, recursive=False)
                time_str = time_str.strip() if time_str else ""

                raw_price = link.get("data-price", "").strip()
                price_num = parse_price(raw_price)

                if "past" in link.get("class", []) or price_num is None:
                    continue

                events.append({
                    "name": title,
                    "date": date_str,
                    "time": time_str,
                    "place": place,
                    "price_raw": raw_price,
                    "price": price_num,
                    "age": age_rating,
                })

    return events


all_events = []
for url in URLS:
    print(f"Парсинг: {url}")
    try:
        all_events.extend(parse_film_page(url))
    except Exception as e:
        print(f"Ошибка при парсинге {url}: {e}")

if not all_events:
    print("Не удалось собрать ни одного активного сеанса.")
else:
    lines = ["=== СОБРАННЫЕ СЕАНСЫ ===\n"]
    for i, ev in enumerate(all_events, start=1):
        lines.append(
            f"{i}. {ev['name']} | {ev['date']} {ev['time']} | "
            f"{ev['place']} | {ev['price_raw']} | {ev['age']}"
        )

    prices = [ev["price"] for ev in all_events]
    min_price = min(prices)
    max_price = max(prices)
    avg_price = sum(prices) / len(prices)

    cheapest = min(all_events, key=lambda x: x["price"])
    most_expensive = max(all_events, key=lambda x: x["price"])

    place_counts = Counter(ev["place"] for ev in all_events)
    busiest_place, busiest_count = place_counts.most_common(1)[0]

    lines.append("\n=== АНАЛИТИКА ===")
    lines.append(f"Всего активных сеансов: {len(all_events)}")
    lines.append(f"Минимальная цена: {min_price:.2f} руб.")
    lines.append(f"Максимальная цена: {max_price:.2f} руб.")
    lines.append(f"Средняя цена: {avg_price:.2f} руб.")
    lines.append(
        f"Самая загруженная площадка: {busiest_place} (сеансов: {busiest_count})"
    )
    lines.append(
        f"Самый дешёвый сеанс: {cheapest['name']} — {cheapest['place']} "
        f"({cheapest['date']} {cheapest['time']}, {cheapest['price_raw']})"
    )
    lines.append(
        f"Самый дорогой сеанс: {most_expensive['name']} — {most_expensive['place']} "
        f"({most_expensive['date']} {most_expensive['time']}, {most_expensive['price_raw']})"
    )

    result_text = "\n".join(lines)
    print("\n" + result_text)

    with open("lab3/events.txt", "w", encoding="utf-8") as f:
        f.write(result_text)
    print("\nРезультат сохранён в lab3/events.txt")