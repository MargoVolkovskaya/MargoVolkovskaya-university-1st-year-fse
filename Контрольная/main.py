import config
from fetcher import fetch_all_products
from parser import parse_products


def main():
    print("Запуск парсера каталога Onliner...")

    # Скачиваем сырые данные со всех страниц (fetcher)
    raw_products = fetch_all_products()

    if not raw_products:
        print("Не удалось получить данные с сайта. Работа программы завершена.")
        return

    # Обрабатываем данные и считаем цену за 1 МБ (parser)
    parsed_products = parse_products(raw_products)

    # Сортируем массив по ключу 'price_per_mb' от меньшего к большему
    sorted_products = sorted(parsed_products, key=lambda item: item["price_per_mb"])

    #Берем срез из первых N элементов (количество из config.py)
    top_products = sorted_products[:config.TOP_LIMIT]

    # Выводим результат на экран
    print(f"\n{'=' * 25} ТОП-{config.TOP_LIMIT} САМЫХ ДЕШЕВЫХ ЗА 1 МБ {'=' * 25}")
    for index, item in enumerate(top_products, 1):
        print(f"{index}. {item['name']}")
        print(f"   Цена: {item['price']:.2f} BYN | Объем: {item['volume_mb']} МБ | Цена за 1 МБ: {item['price_per_mb']:.5f} BYN")
        print('-' * 80)
main()
