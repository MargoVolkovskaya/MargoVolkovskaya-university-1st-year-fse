import requests
import config

def fetch_all_products(base_url=config.BASE_URL):

    params = {"page": 1}
    all_products = []

    # Забираем первую страницу
    response = requests.get(config.BASE_URL, params=params)

    if response.status_code == 200:
        data = response.json()
        total_pages = data["page"]["last"]
        # print(f"Найдено страниц: {total_pages}")

        # Сразу сохраняем товары с 1-й страницы, чтобы не запрашивать её повторно
        all_products.extend(data["products"])

        # Цикл со 2-й страницы
        for page_num in range(2, total_pages + 1):
            params["page"] = page_num

            resp = requests.get(config.BASE_URL, params=params)

            if resp.status_code == 200:
                page_data = resp.json()
                products = page_data["products"]
                all_products.extend(products)
            # print(f"Страница {page_num} обработана. Товаров: {len(products)}")
            else:
                print(f"Ошибка при загрузке страницы {page_num}: код {resp.status_code}")
    else:
        print(f"Не удалось получить первую страницу. Код ошибки: {response.status_code}")
    return all_products
