import re


def extract_volume_mb(product):
#Извлекает объем памяти из первого элемента description_list (например, '32 ГБ') и переводит его в мегабайты (МБ)

    desc_list = product.get("description_list", [])
    if not desc_list:
        return None

    # общий объем
    volume_str = desc_list[0]

    # Ищем число (целое или с точкой) и единицу измерения (ТБ, ГБ, МБ)
    match = re.search(r"(\d+(?:\.\d+)?)\s*(ТБ|ГБ|МБ)", volume_str, re.IGNORECASE)
    if not match:
        return None

    value = float(match.group(1))
    unit = match.group(2).upper()

    if unit == "ТБ":
        return value * 1024 * 1024
    elif unit == "ГБ":
        return value * 1024
    elif unit == "МБ":
        return value

    return None


def parse_products(raw_products):
# Принимает список сырых товаров от API, рассчитывает цену за 1 МБ и возвращает список словарей с нужными полями.

    parsed_list = []

    for item in raw_products:
        # есть ли у товара цена (если нет в продаже, пропускаем)
        prices = item.get("prices")
        if not prices or not prices.get("price_min"):
            continue

        price = float(prices["price_min"]["amount"])

        # Получаем объем в МБ через вспомогательную функцию
        volume_mb = extract_volume_mb(item)
        if not volume_mb or volume_mb <= 0:
            continue

        #Считаем цену за 1 МБ
        price_per_mb = price / volume_mb

        #Формируем аккуратный словарь с нужными по заданию полями
        parsed_list.append({
            "name": item.get("full_name", item.get("name")),
            "price": price,
            "volume_mb": int(volume_mb),
            "price_per_mb": price_per_mb
        })

    return parsed_list