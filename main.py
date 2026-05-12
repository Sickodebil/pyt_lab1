import requests
from bs4 import BeautifulSoup

url = 'https://omsk.110km.ru/vybor/kupit-deshevie-avto-omsk/'
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}


def parse_cars():
    response = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(response.text, 'html.parser')
    cards = soup.find_all('div', class_='sale-prev__main')

    if not cards:
        print("Карточки не найдены")
        return []

    print(f"Найдено: {len(cards)}")

    cars = []
    for card in cards[:20]:
        header = card.find('a', class_='sale-prev__header')
        marka_model = header.get_text(strip=True) if header else 'Не найдено'

        descr = card.find('div', class_='sale-prev__descr')
        komplektaciya = '—'
        if descr:
            descr_link = descr.find('a')
            komplektaciya = descr_link.get_text(strip=True) if descr_link else '—'

        price = card.find('span', class_='sale-prev__price-cost')
        cena = price.get_text(strip=True) if price else 'Цена не указана'

        tech_block = card.find('div', class_='sale-prev__main-tech')
        god = '—'
        probeg = '—'
        if tech_block:
            paragraphs = tech_block.find_all('p')
            if len(paragraphs) >= 1:
                god = paragraphs[0].get_text(strip=True)
            if len(paragraphs) >= 2:
                probeg = paragraphs[1].get_text(strip=True)

        tech = card.find('p', class_='sale-prev__tech')
        tekh_harakteristiki = tech.get_text(strip=True) if tech else '—'

        cars.append({
            'Марка_модель': marka_model,
            'Комплектация': komplektaciya,
            'Цена': cena,
            'Год': god,
            'Пробег': probeg,
            'Тех_характеристики': tekh_harakteristiki
        })

    return cars

def save_results(cars):
    with open('cars.txt', 'w', encoding='utf-8') as f:
        f.write("Список автомобилей \n")
        f.write("=" * 70 + "\n\n")

        for i, car in enumerate(cars, 1):
            f.write(f"{i}. {car['Марка_модель']}\n")
            f.write(f"   Комплектация: {car['Комплектация']}\n")
            f.write(f"   Цена: {car['Цена']}\n")
            f.write(f"   Год: {car['Год']}\n")
            f.write(f"   Пробег: {car['Пробег']}\n")
            f.write(f"   Тех. характеристики: {car['Тех_характеристики']}\n\n")
            f.write("-" * 70 + "\n\n")

    print(f"\nСохранено {len(cars)} объявлений")

if __name__ == "__main__":
    cars_data = parse_cars()
    save_results(cars_data)