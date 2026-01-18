from bs4 import BeautifulSoup
from curl_cffi import requests
import json
from time import sleep
import os
import random
import sqlite3




# ==========================================
# ПУТИ И ДИНАМИЧЕСКАЯ ГЕНАРЦИЯ НУЖНЫХ ХЕДЕРСОВ
# ==========================================


CITY_HASH_ODESA = "f8f1d645ccc3581fcd387a1b20a76b04b7d9879049f91a5a72b29d54137ebfdaa%3A2%3A%7Bi%3A0%3Bs%3A22%3A%22LAST_CITY_SEGMENT_NAME%22%3Bi%3A1%3Bs%3A5%3A%22odesa%22%3B%7D"
CF_CLEARANCE = "yOQIncHuaXWmVbXdIIEX66tv_W4LUp_DPvyZwCBAazo-..."
HEADERS = {}
# Актуальный User-Agent для iPhone 14 Pro Max на iOS 17
IPHONE_UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"

home_url = "https://www.atbmarket.com"

session = requests.Session()

CATALOG_FILE = "atb_catalog_file.html"
CITIES_FILE = "cities_unique.json"
STORES_FILE = "all_atb_stores.json" #  если нужно пройтись по всем магазинам или отсюда брать нужные магазины
TEST_STORES_FILE = "for_test_stores.json"

# СТАТИЧНЫЙ ОДЕССКИЙ ХЕДЕРС НА ВСЯКИЙ СЛУЧАЙ

# headers = {
#     'authority': 'www.atbmarket.com',
#     'accept': 'application/json, text/plain, */*',
#     'accept-language': 'uk,en-US;q=0.9,en;q=0.8,ru;q=0.7',
#
#     'cookie': 'lang=uk; _sessionfront=l3tvu74jv77f7s98c701dt3kdu; _csrf-shop=2f99ce0fb312a6299e1f25bde1e674a68cb85e8ff19b06d03d661b2b02192c1ca%3A2%3A%7Bi%3A0%3Bs%3A10%3A%22_csrf-shop%22%3Bi%3A1%3Bs%3A32%3A%22jdn6DlaoceHy1obaBtKQeDSeH5qQ8H54%22%3B%7D; _gcl_aw=GCL.1768311518.CjwKCAiA95fLBhBPEiwATXUsxDvp3195mHonsEnTvaTUktyHIkNkulWW7UwUUFxXtR30c6TzDnEQrxoCv5IQAvD_BwE; _gcl_gs=2.1.k1$i1768311517$u129022940; _gcl_au=1.1.1013057465.1768311518; _ms=e6b9f071-ac53-4578-92a5-6654476a0f16; sc=1CECF5E9-4917-7CDE-C04A-20BD371E8276; _gid=GA1.2.852530219.1768311518; _gac_UA-162822870-1=1.1768311518.CjwKCAiA95fLBhBPEiwATXUsxDvp3195mHonsEnTvaTUktyHIkNkulWW7UwUUFxXtR30c6TzDnEQrxoCv5IQAvD_BwE; _fbp=fb.1.1768311518152.113546148739373238; _hjSessionUser_1764046=eyJpZCI6IjhkOGM3YzdhLThkMjMtNWY0OC1hMDJmLTRjMmZkZWIyMGM4MCIsImNyZWF0ZWQiOjE3NjgzMTE1MTgwMzgsImV4aXN0aW5nIjp0cnVlfQ==; natbdelivery=0; _ms_s=1; viewedprod=a%3A2%3A%7Bi%3A0%3Bs%3A6%3A%22156366%22%3Bi%3A1%3Bs%3A6%3A%22188671%22%3B%7D; banner=1603%2C1047%2C1551%2C1617%2C1583%2C1375%2C1615%2C1607%2C1613%2C1435; _hjSession_1764046=eyJpZCI6IjllNzQzODRlLWZjNDEtNGVkNi04YmQzLWFlN2ZhMmIzOGE0ZCIsImMiOjE3Njg1MDQzNDU2NzUsInMiOjAsInIiOjAsInNiIjowLCJzciI6MCwic2UiOjAsImZzIjowLCJzcCI6MH0=; nstore_id=766; ncityid=543; LAST_CITY_SEGMENT_NAME=f8f1d645ccc3581fcd387a1b20a76b04b7d9879049f91a5a72b29d54137ebfdaa%3A2%3A%7Bi%3A0%3Bs%3A22%3A%22LAST_CITY_SEGMENT_NAME%22%3Bi%3A1%3Bs%3A5%3A%22odesa%22%3B%7D; _gat_gtag_UA_162822870_1=1; cf_clearance=XkYBAB3LmZvrSwwEicx_tte7mVxjZj0f_II398tp0II-1768505471-1.2.1.1-erpd8vqRKujIRsRraUUZBhdJMaiVcjCkAd_ASlilMoyCCjcITzY5JlqvWCDA5GagXM7WbY2dJP7z02CCDPeSuOp_6T473I0nOAQXvR2aGNmp85XeapMBP0W9Az3Q6d8OHLdtSlUud1M_9t5jbSOA87MzBItS8CmgzOlAI_.U5el8OKcQrPspQ7a000qOb3eewlwqOJF_7cnvXpvoLSlwOfdcpbuxpW2EtfRxqs1iyuc; _ga_6MXFKBMVX6=GS2.1.s1768503915$o19$g1$t1768505494$j38$l0$h0; _ga=GA1.2.20448822.1768311518; __cf_bm=8Bt9n16Nt4S.RF6EsqgSe32k6DlmAjwAuWhi.cXcDxw-1768505494-1.0.1.1-AnXssIJMYVDKA0yW8ai9ZK7dTI4JMpgnfF8Vu05PBYu88FzrGTVCaTZ1sPVAMlpuFrcNtXneAH2rzFipwxNYFAB17u8topnPerQ4ZwTt0ig',
#
#     'priority': 'u=1, i',
#     'referer': 'https://www.atbmarket.com/',
#     'sec-fetch-dest': 'empty',
#     'sec-fetch-mode': 'cors',
#     'sec-fetch-site': 'same-origin',
#     'x-requested-with': 'XMLHttpRequest',
#     # Подпись iPhone
#     'user-agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'
# }


def generate_store_headers(store_id):
    """
    Формирует индивидуальный набор HTTP-заголовков для выполнения запросов
    от лица конкретного магазина.

    Аргументы (Args):
        store_id (int/str): Уникальный идентификатор магазина (nstore_id)
                            в системе АТБ.

    Возвращает (Returns):
        dict: Словарь с HTTP-заголовками, включая User-Agent, Referer и
              корректно сформированную строку Cookie.

    Особенности (Notes):
        - Управление контекстом: динамически вставляет store_id в строку Cookie,
          что позволяет серверу АТБ отдавать цены и наличие конкретного филиала.
        - Эмуляция устройства: использует константу IPHONE_UA для имитации
          запроса из мобильного приложения или браузера iOS.
        - Локализация: принудительно устанавливает украинский язык (lang=uk)
          и привязку к Одесскому региону через ncityid и CITY_HASH_ODESA.
        - Обход защиты: включает актуальный токен `cf_clearance` для прохождения
          проверки безопасности Cloudflare.
    """
    return {
        'Host': 'www.atbmarket.com',
        'User-Agent': IPHONE_UA,
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'uk-UA,uk;q=0.9',
        'X-Requested-With': 'XMLHttpRequest',
        'Referer': 'https://www.atbmarket.com/uk/shop/catalog/odesa/543',
        'Connection': 'keep-alive',
        'Cookie': (
            f'lang=uk; ncityid=543; nstore_id={store_id}; '
            f'LAST_CITY_SEGMENT_NAME={CITY_HASH_ODESA}; '
            f'cf_clearance={CF_CLEARANCE}'
        )
    }





# ==========================================
# ЗАГРУЗКА ФАЙЛОВ HTML
# ==========================================

def check_and_save_main_page(home_url, headers):
    """
    Выполняет пробный запрос к главной странице для проверки актуальности
    сессионных данных и сохранения базового HTML-файла.

    Аргументы (Args):
        home_url (str): Адрес главной страницы сайта (https://www.atbmarket.com/).
        headers (dict): Статичный словарь заголовков с актуальными Cookie и User-Agent.

    Возвращает (Returns):
        bool: True, если доступ получен и файл сохранен.
              False, если сайт вернул блокировку или неполные данные.

    Особенности (Notes):
        - Метод "Impersonate": Использует TLS-отпечаток Chrome 110 для
          маскировки Python-запроса под реальный браузер.
        - Валидация: Проверяет наличие ключевого слова "catalog" в тексте ответа,
          что гарантирует успешный обход защиты Cloudflare.
        - Локальное кширование: Сохраняет результат в 'atb_catalog.html', чтобы
          другие функции (например, парсер категорий) могли работать с файлом без запросов к сети.
    """
    print(f"🌐 Проверка доступа к {home_url}...")

    try:
        # Используем curl_cffi для имитации браузера
        response = requests.get(
            home_url,
            headers=headers,
            impersonate="chrome110",
            timeout=15
        )

        if response.status_code == 200 and "catalog" in response.text:
            print("✅ Ура! Защита пройдена, каталог доступен.")

            # Сохраняем страницу для дальнейшего извлечения категорий
            with open("atb_catalog_file.html", "w", encoding="utf-8") as f:
                f.write(response.text)

            print("💾 Главная страница сохранена в 'atb_catalog.html'")
            return True
        else:
            print("❌ Доступ ограничен. Вероятно, нужно обновить 'cf_clearance' или другие куки в заголовках.")
            return False

    except Exception as e:
        print(f"⚠️ Ошибка при попытке входа: {e}")
        return False


def fetch_all_stores_by_cities(cities_file, headers):
    """
    Сканирует все города из базы и собирает полные данные о магазинах,
    объединяя адреса из HTML и координаты из JSON-ответа API.

    Аргументы (Args):
        cities_file (str): Путь к JSON-файлу со списком городов (id и name).
        headers (dict): Заголовки запроса для обхода защиты.

    Возвращает (Returns):
        list[dict]: Список городов, каждый из которых содержит массив объектов
                    магазинов с ID, адресом, координатами и графиком работы.

    Особенности (Notes):
        - Интеллектуальное сопоставление (Mapping): Создает временный словарь `coords_map`
          для мгновенного поиска координат по ID магазина, что оптимизирует
          скорость обработки (сложность O(n) вместо O(n²)).
        - Имитация браузера: Использует impersonate="chrome110" через curl_cffi
          для прохождения проверок TLS-фингерпринтинга.
        - Парсинг гибридных данных: Извлекает текстовые данные из HTML-разметки
          внутри JSON-ответа (`optselect`), обогащая их атрибутами из объектов координат.
        - Отказоустойчивость: Обернута в блоки try-except для продолжения сбора данных
          при локальных ошибках в отдельных городах.
    """
    with open(cities_file, 'r', encoding='utf-8') as f:
        cities = json.load(f)

    all_data = []
    print(f"📡 Запуск глобального сбора данных о магазинах...")

    for city in cities:
        city_id = city.get('id')
        city_name = city.get('name')

        print(f"🌆 Обработка города: {city_name}...")

        url = "https://www.atbmarket.com/site/getstoreattr"
        params = {
            'city': city_id,
            'generator': 0,
            'help_point': 0,
            'store_number': ''
        }

        try:
            response = requests.get(
                url,
                params=params,
                headers=headers,
                impersonate="chrome110",
                timeout=15
            )

            if response.status_code == 200:
                json_data = response.json()

                # 1. Создаем карту координат для мгновенного поиска по ID
                coords_map = {str(c['id']): c for c in json_data.get('coordinates', [])}

                # 2. Парсим HTML-блок с адресами
                soup = BeautifulSoup(json_data.get('optselect', ''), 'html.parser')
                options = soup.find_all('option')

                city_stores = []
                for opt in options:
                    sid = opt.get('value')
                    if not sid:
                        continue

                    # 3. Объединяем данные адреса и координаты
                    store_coords = coords_map.get(sid, {})

                    city_stores.append({
                        'id': sid,
                        'address': opt.text.strip(),
                        'store_num': opt.get('storenum'),
                        'lat': store_coords.get('lat'),
                        'lng': store_coords.get('lng'),
                        'worktime': opt.get('worktime')
                    })

                all_data.append({
                    'city': city_name,
                    'stores': city_stores
                })
            else:
                print(f"⚠️ Ошибка {response.status_code} для {city_name}")

        except Exception as e:
            print(f"❌ Ошибка на городе {city_name}: {e}")

    return all_data


def download_categories_htmls(category_gen, HEADERS, target_folder):
    """
        Скачивает HTML-контент страниц категорий в папку конкретного магазина.
        Работает как генератор, возвращая путь к каждому скачанному файлу.

        Аргументы (Args):
            category_gen (iterable): Список или генератор URL-адресов (категории или пагинация).
            HEADERS (dict): Заголовки с актуальным nstore_id для конкретного магазина.
            target_folder (str): Путь к папке магазина (например, 'data_store_914'),
                                 куда будут сохранены файлы.

        Генерирует (Yields):
            str: Полный путь к сохраненному файлу (например, "data_store_914/page_alkogol.html").

        Особенности (Notes):
            - Создает целевую папку target_folder, если она отсутствует.
            - Имена файлов строятся на основе 'slug' из URL для предотвращения конфликтов.
            - Использует curl_cffi (impersonate) для обхода TLS-фингерпринтинга Cloudflare.
            - Соблюдает рандомные паузы (2-4 сек) для имитации поведения человека.
    """

    # Если папка магазина еще не создана — создаем её
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)

    for url in category_gen:
        # Формируем имя файла из URL
        category_slug = url.split('/')[-1].replace('?', '_').replace('=', '_') or "index"

        # ВАЖНО: теперь путь строится динамически в переданную папку
        file_name = f"page_{category_slug}.html"
        file_path = os.path.join(target_folder, file_name)

        print(f"📡 Загрузка: {url}")

        try:
            # Используем impersonate для обхода защиты
            response = session.get(url, headers=HEADERS, impersonate="chrome110")

            if response.status_code == 200:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(response.text)

                print(f"✅ Сохранено в: {file_path}")

                # Возвращаем путь к файлу для дальнейшего парсинга пагинации
                yield file_path

                # Рандомная пауза, чтобы не злить Cloudflare
                sleep(random.uniform(2, 4))
            else:
                print(f"⚠️ Ошибка {response.status_code} для {url}")

        except Exception as e:
            print(f"❌ Сбой на ссылке {url}: {e}")



def download_all_data(category_gen, HEADERS, target_folder):
    """
    Выполняет полный цикл загрузки данных для одного магазина: скачивает первые страницы
    категорий и все найденные страницы пагинации в персональную папку.

    Аргументы (Args):
        category_gen (iterable): Генератор кортежей (имя_категории, url_категории).
        HEADERS (dict): Заголовки с nstore_id, специфичным для текущего магазина.
        target_folder (str): Путь к персональной папке магазина (например, 'data_store_914').

    Возвращает (Returns):
        None: Наполняет указанную папку HTML-файлами для последующего офлайн-парсинга.

    Особенности (Notes):
        - Двухэтапная загрузка: сначала скачивается базовая страница для анализа
          количества страниц в категории.
        - Автоматическая докачка: если найдена пагинация, скачиваются все остальные страницы.
        - Изоляция данных: файлы сохраняются строго в target_folder, что предотвращает
          смешивание цен разных магазинов.
        - Принудительный вызов: использует list() для активации генератора download_categories_htmls.
    """
    print(f"🚀 Начинаем фазу скачивания в папку: {target_folder}")

    for category_name, cat_url in category_gen:
        print(f"📡 Категория: {category_name}")

        # Передаем target_folder внутрь функции скачивания
        # (Тебе нужно добавить этот аргумент и в определение download_categories_htmls!)
        first_page_gen = download_categories_htmls([cat_url], HEADERS, target_folder)

        try:
            # Получаем путь к скачанному файлу первой страницы
            first_page_path = next(first_page_gen)

            with open(first_page_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'lxml')

            # Ищем дополнительные страницы (пагинацию)
            pagination_urls = get_all_pages_in_category(soup, cat_url)

            if len(pagination_urls) > 1:
                other_pages = pagination_urls[1:]
                print(f"📄 Найдено доп. страниц: {len(other_pages)}. Скачиваем...")

                # Запускаем скачивание остальных страниц в ту же папку
                list(download_categories_htmls(other_pages, HEADERS, target_folder))

        except StopIteration:
            print(f"⚠ Ссылок для скачивания не найдено в {cat_url}")
        except Exception as e:
            print(f"⚠ Ошибка при скачивании {cat_url}: {e}")



def download_all_stores_data(stores_list, main_page_file, home_url):
    """
        Управляет процессом циклического скачивания данных для всей сети магазинов.
        Создает изолированную структуру папок и обновляет сетевые параметры для каждого филиала.

        Аргументы (Args):
            stores_list (list[dict]): Список словарей с данными магазинов,
                                     содержащий их ID и адреса.
            main_page_file (str): Путь к локальному HTML-файлу главной страницы
                                  для извлечения ссылок на категории.
            home_url (str): Базовый URL сайта (https://www.atbmarket.com).

        Возвращает (Returns):
            None: Результатом работы являются созданные папки с сохраненными HTML-файлами.

        Особенности (Notes):
            - Динамическая конфигурация: перед скачиванием каждого магазина вызывает
              `switch_to_store`, чтобы обновить Cookie и nstore_id в HEADERS.
            - Безопасное именование: очищает адрес магазина от спецсимволов и пробелов
              для корректного создания папок в файловой системе (Windows/Linux).
            - Автоматизация папок: самостоятельно создает директории `data_store_{id}`,
              если они еще не существуют.
            - Иерархический вызов: делегирует задачу скачивания функции `download_all_data`,
              передавая ей индивидуальные параметры магазина.
    """

    for store in stores_list:
        print(f"\n🏢 ОБРАБОТКА МАГАЗИНА: {store['address']} (ID: {store['id']})")

        # Подготовка папки
        clean_address = store['address'].replace(" ", "_").replace(".", "").replace(",", "")[:15]
        folder_name = f"data_store_{store['id']}"

        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
            print(f"📁 Создана папка: {folder_name}")

        # 1. Настройка заголовков (куки конкретного магазина)
        switch_to_store(store['id'])

        # 2. Получение списка категорий
        category_gen = get_all_category_urls(main_page_file, home_url)

        # 3. Запуск процесса скачивания
        # Используем глобальную переменную HEADERS, которую обновил switch_to_store
        download_all_data(category_gen, HEADERS, folder_name)

    print("\n✅ Сбор данных по всем магазинам завершен.")


def switch_to_store(store_id):
    """
    Обновляет глобальную конфигурацию сетевых заголовков для переключения
    контекста на конкретный магазин.

    Аргументы (Args):
        store_id (int/str): Идентификатор целевого магазина, для которого
                            необходимо сформировать заголовки.

    Возвращает (Returns):
        None: Функция модифицирует глобальную переменную `HEADERS` напрямую.

    Особенности (Notes):
        - Использование `global`: функция принудительно обновляет переменную
          HEADERS в глобальной области видимости, что позволяет всем сетевым
          функциям автоматически использовать актуальные Cookie.
        - Интеграция: является связующим звеном между логикой выбора магазина
          и функцией генерации низкоуровневых заголовков `generate_store_headers`.
        - Логирование: выводит уведомление в консоль, что позволяет отслеживать
          момент смены магазина при массовом скачивании данных.
    """
    global HEADERS
    HEADERS = generate_store_headers(store_id)
    print(f"[Настройка] Глобальные заголовки обновлены для магазина ID: {store_id}")



# ==========================================
# ПАРСИНГ HTML (Scraping)
# ==========================================

def extract_cities_from_html(html_file):
    """
    Парсит локальный HTML-файл главной страницы и извлекает список всех городов,
    доступных в сети АТБ.

    Аргументы (Args):
        html_file (str): Путь к сохраненному файлу 'atb_catalog.html'.

    Возвращает (Returns):
        list[dict]: Список словарей, где каждый элемент содержит 'id' и 'name' города.
                    Пример: [{'id': '543', 'name': 'Одеса'}, ...]

    Особенности (Notes):
        - Поиск элементов: Ищет теги <option> внутри выпадающего списка выбора городов.
        - Очистка данных: Исключает пустые значения и технические пункты (например, "Оберіть місто").
        - Уникальность: Гарантирует отсутствие дубликатов городов в итоговом списке.
    """
    if not os.path.exists(html_file):
        print(f"❌ Файл {html_file} не найден! Сначала запустите проверку доступа.")
        return []

    with open(html_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'lxml')

    city_options = soup.find_all('option')

    cities_list = []
    seen_ids = set()

    for opt in city_options:
        city_id = opt.get('value')
        city_name = opt.text.strip()

        # Пропускаем пустые значения и заголовки типа "Выберите город"
        if city_id and city_id.isdigit() and city_id not in seen_ids:
            cities_list.append({
                'id': int(city_id),
                'name': city_name
            })
            seen_ids.add(city_id)

    print(f"🏙 Найдено городов: {len(cities_list)}")
    return cities_list



def get_all_category_urls(file_path, home_url ):

    """
        Извлекает названия и ссылки на все категории товаров из локального файла каталога.

        Аргументы (Args):
            file_path (str): Путь к локальному HTML-файлу с дампом главной страницы каталога
                             (например, "atb_catalog.html").
            home_url (str): Базовый адрес сайта (например, "https://www.atbmarket.com"),
                            используется для сборки полных ссылок.

        Генерирует (Yields):
            tuple: Пара (category_name, full_url), где:
                - category_name (str): Название категории (например, "Бакалія").
                - full_url (str): Полная прямая ссылка на страницу данной категории.

        Пример использования:
            category_gen = get_all_category_urls("atb_catalog.html", "https://atb.ua")
            for name, url in category_gen:
                print(f"Найдена категория: {name} -> {url}")
    """

    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()

    soup = BeautifulSoup(html, 'lxml')
    catalog_container = soup.find("div", id="catalog-category")

    if not catalog_container:
        print("❌ Контейнер #catalog-category не найден. Проверь дамп!")
        return

    # Находим все ссылки категорий
    category_links = catalog_container.find_all('a', class_='category-menu__link-wrap')
    dropdown_links = catalog_container.select(".category-dropdown__list a")

    all_links = category_links + dropdown_links
    unique_urls = set()
    exclude_list = ['economy', 'novetly', 'promo']

    for link in all_links:
        href = link.get('href')
        if not href:
            continue

        full_url = home_url + href if href.startswith('/') else href

        if any(word in full_url.lower() for word in exclude_list):
            continue

        if "/catalog/" in full_url and full_url not in unique_urls:
            unique_urls.add(full_url)

            # --- ИСПРАВЛЕННЫЙ ЗАХВАТ ИМЕНИ ---
            # Ищем span с текстом внутри текущей ссылки <a>
            name_span = link.find("span", class_="category-menu__link")

            if name_span:
                category_name = name_span.get_text(strip=True)
            else:
                # Если span не найден (например, в dropdown_links другая структура),
                # берем весь текст ссылки как запасной вариант
                category_name = link.get_text(strip=True)
            # ---------------------------------

            yield category_name, full_url




def parse_products(soup, home_url, category_name):
    """
        Парсит HTML-контент страницы категории и извлекает данные о товарах.

        Аргументы (Args):
            soup (BeautifulSoup): Объект BeautifulSoup со считанным HTML-кодом страницы.
                                  Получается из файла в папке 'html_cache'.
            home_url (str): Базовый адрес сайта (например, "https://www.atbmarket.com")
                            для формирования полных ссылок на карточки товаров.
            category_name (str): Название текущей категории товаров для добавления в словарь.
                                 Берется из итератора категорий.

        Возвращает (Returns):
            list[dict]: Список словарей, где каждый словарь содержит:
                - category (str): Название категории.
                - name (str): Название товара.
                - link (str): Полная ссылка на товар.
                - price (float): Актуальная цена.
                - old_price (float|None): Старая цена (если есть).
                - is_promo (bool): Флаг наличия скидки.
                - discount (str|None): Процент скидки в строковом формате (например, "25%").

        Пример использования:
            products = parse_products(p_soup, "https://atb.ua", "Молочні продукти")
    """
    products_on_page = soup.find_all("article")
    page_results = []

    for article in products_on_page:
        name_element = article.find("div", class_="catalog-item__title")
        if name_element is None:
            continue

        name = name_element.text.strip()

        link_tag = name_element.find("a")
        if link_tag is None:
            continue
        final_link = home_url + link_tag.get("href")

        # ПАРСИНГ ЦЕН
        price_now_tag = article.find("data", class_="product-price__top")
        price_now = float(price_now_tag.get("value")) if price_now_tag else 0.0

        price_old_tag = article.find("data", class_="product-price__bottom")
        if price_old_tag:
            price_old = float(price_old_tag.get("value"))
            is_promo = True
            discount = round(((price_old - price_now) / price_old) * 100)
        else:
            price_old = None
            is_promo = False
            discount = 0

        item_data = {
            "category": category_name,
            "name": name,
            "link": final_link,
            "price": price_now,
            "old_price": price_old,
            "is_promo": is_promo,
            "discount": f"{discount}%" if is_promo else None
        }
        page_results.append(item_data)

    return page_results



def get_all_pages_in_category(soup, category_url):
    """
        Анализирует пагинацию на странице категории и формирует список ссылок на все её страницы.

        Аргументы (Args):
            soup (BeautifulSoup): Объект BeautifulSoup первой страницы категории.
                                  Используется для поиска кнопок с номерами страниц внизу сайта.
            category_url (str): Прямая ссылка на текущую категорию (например, ".../catalog/alkogol").
                                Служит базой для создания ссылок вида ?page=2.

        Возвращает (Returns):
            list[str]: Полный список URL-адресов всех страниц в категории.
                       Всегда включает в себя исходный category_url как первую страницу.

        Особенности (Notes):
            - Функция игнорирует стрелки «вперед/назад» (slider-arrow) и берет только числовые значения.
            - Если пагинация не найдена, вернет список только с одной (текущей) страницей.
            - Логика построена на поиске максимального числа в списке страниц.

        Пример использования:
            all_pages = get_all_pages_in_category(first_soup, "https://atb.ua/catalog/beer")
            # Результат: [".../beer", ".../beer?page=2", ".../beer?page=3"]
    """

    # 1. Сначала добавляем саму первую страницу
    all_pages = [category_url]

    # 2. Ищем блоки пагинации (твой проверенный код)
    pagination_items = soup.find_all("li", class_="product-pagination__item")
    page_numbers = []

    for item in pagination_items:
        classes = item.get("class")
        if classes and "slider-arrow" in classes:
            continue

        text = item.get_text(strip=True)
        if text.isdigit():
            page_numbers.append(int(text))

    # 3. Если нашли страницы, генерируем ссылки для докачки
    if page_numbers:
        max_page = max(page_numbers)
        # Начинаем со 2-й, так как 1-я уже в списке
        for page_num in range(2, max_page + 1):
            all_pages.append(f"{category_url}?page={page_num}")

    return all_pages



def parse_single_store_folder(folder_name, main_page_file, home_url):
    """
        Осуществляет глубокий парсинг всех локальных HTML-файлов, относящихся
        к конкретному магазину.

        Аргументы (Args):
            folder_name (str): Путь к папке магазина (например, 'data_store_1282'),
                               в которой хранятся скачанные файлы.
            main_page_file (str): Путь к файлу главной страницы для генерации
                                  списка категорий.
            home_url (str): Базовый URL сайта для формирования полных ссылок.

        Возвращает (Returns):
            list[dict]: Объединенный массив словарей (товаров), собранный из всех
                        категорий и страниц пагинации данного магазина.

        Особенности (Notes):
            - Динамический поиск: функция сопоставляет 'slug' категории с именами
              файлов, чтобы обрабатывать только нужные данные.
            - Поддержка пагинации: автоматически находит и парсит все страницы
              одной категории (page_xxx_1, page_xxx_2 и т.д.).
            - Агрегация данных: использует `list.extend()` для объединения товаров
              из разных файлов в один плоский список.
            - Безопасность: работает исключительно в рамках переданной папки,
              исключая смешивание данных разных филиалов.
    """

    store_products = []
    category_gen = get_all_category_urls(main_page_file, home_url)

    for category_name, cat_url in category_gen:
        cat_slug = cat_url.split('/')[-1].replace('?', '_').replace('=', '_') or "index"

        # Находим файлы этой категории внутри папки магазина
        category_files = [
            os.path.join(folder_name, f)
            for f in os.listdir(folder_name)
            if f.startswith(f"page_{cat_slug}") and f.endswith(".html")
        ]

        for file_path in category_files:
            with open(file_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'lxml')
                found = parse_products(soup, home_url, category_name)
                store_products.extend(found)

    return store_products


def process_all_stores_folders(stores_list, main_page_file, home_url):
    """
        Координирует процесс парсинга для всех магазинов: обходит папки,
        запускает извлечение данных и инициирует сохранение результатов.

        Аргументы (Args):
            stores_list (list[dict]): Список словарей с данными магазинов (из JSON).
            main_page_file (str): Путь к локальному HTML-файлу главной страницы.
            home_url (str): Базовый адрес сайта (для формирования ссылок).

        Возвращает (Returns):
            None: Функция управляет рабочим процессом и сохраняет файлы на диск.

        Особенности (Notes):
            - Автоматическая проверка: перед началом парсинга проверяет наличие
              соответствующей папки (data_store_{id}).
            - Декомпозиция: разделяет ответственность между `parse_single_store_folder`
              (чтение файлов) и `save_results` (запись итогов).
            - Отказоустойчивость: если папка магазина отсутствует или пуста,
              скрипт не падает, а выводит предупреждение и переходит к следующему.
            - Информативность: выводит в консоль текущий статус обработки для
              визуального мониторинга прогресса.
    """

    print("\n🔍 Начинаем глобальный парсинг всех магазинов...")

    for store in stores_list:
        folder_name = f"data_store_{store['id']}"

        print(f"📦 Обработка: {store['address']}...")

        if not os.path.exists(folder_name):
            print(f"⚠️ Пропуск: папка {folder_name} не существует.")
            continue

        # ВЫЗОВ первой функции
        products = parse_single_store_folder(folder_name, main_page_file, home_url)

        # ВЫЗОВ функции сохранения
        if products:
            save_results(products, store['id'])
        else:
            print(f"😢 В магазине {store['id']} товаров не найдено.")


# ==========================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ==========================================


def sort_by_name(input_file, output_file):                   # если есть сомнения в парвильном удалении дублей, сортирем основной джейсок по имени

    """
        Выполняет алфавитную сортировку товаров по названию для удобного визуального анализа данных.
        Особенно полезна для проверки корректности работы парсера и поиска скрытых дубликатов.

        Аргументы (Args):
            input_file (str): Путь к исходному JSON-файлу (например, "atb_all_products_raw.json").
                              Брать из выходных данных функции сохранения.
            output_file (str): Путь для сохранения отсортированного результата
                               (например, "atb_sorted_by_name.json").

        Возвращает (Returns):
            None: Функция читает данные из одного файла и записывает их в другой.

        Особенности (Notes):
            - Устойчивость к регистру: Благодаря `.lower()` товары "Апельсин" и "апельсин"
              окажутся рядом, а не в разных концах списка.
            - Чистка данных: `.strip()` удаляет случайные пробелы, которые могли попасть
              в название при парсинге с сайта.
            - Используется для отладки: позволяет увидеть, сколько раз один и тот же товар
              встречается в разных категориях (дубли встанут друг за другом).

        Пример использования:
            sort_by_name("atb_all_products_raw.json", "debug_sorted.json")
    """
    if not os.path.exists(input_file):
        print(f"❌ Файл {input_file} не найден!")
        return

    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Сортировка по полю name
    # .strip() убирает случайные пробелы в начале/конце
    # .lower() делает так, чтобы 'а' и 'А' стояли рядом
    sorted_data = sorted(data, key=lambda x: x.get('name', '').strip().lower())

    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(sorted_data, f, ensure_ascii=False, indent=4)

    print(f"✅ Готово! Товары отсортированы по имени.")
    print(f"📄 Результат сохранен в: {output_file}")


def save_results(all_found_products, store_id):
    """
        Выполняет финальную обработку и сохранение данных для конкретного магазина.
        Разделяет товары на полный список и список уникальных позиций.

        Аргументы (Args):
            all_found_products (list[dict]): Массив данных о товарах, собранный
                                             из папки конкретного магазина.
            store_id (str/int): Идентификатор магазина, используемый для именования файлов.

        Возвращает (Returns):
            None: Результаты записываются в персональные JSON-файлы магазина.

        Особенности (Notes):
            - Изоляция данных: создает уникальные файлы для каждого магазина, используя store_id.
            - Сохраняет два типа отчетов:
                1. 'atb_products_store_{id}_raw.json' — все найденные в папке записи.
                2. 'atb_products_store_{id}_unique.json' — только уникальные товары магазина.
            - Вызывает `remove_duplicates` для очистки данных конкретного филиала.
            - Запускает `sort_for_discounts` для анализа акций в данном магазине.
    """
    # Теперь имена файлов зависят от ID магазина
    raw_file = f"atb_products_store_{store_id}_raw.json"
    unique_file = f"atb_products_store_{store_id}_unique.json"

    # Сохраняем "сырой" список для этого конкретного магазина
    with open(raw_file, "w", encoding="utf-8") as f:
        json.dump(all_found_products, f, ensure_ascii=False, indent=4)

    # Убираем дубликаты (в рамках этого магазина)
    unique_products = remove_duplicates(all_found_products)

    with open(unique_file, "w", encoding="utf-8") as f:
        json.dump(unique_products, f, ensure_ascii=False, indent=4)

    print(f"✅ Магазин {store_id} сохранен | Всего: {len(all_found_products)} | Уникальных: {len(unique_products)}")

    # Сортировка скидок (если функция внутри это умеет)
    print_price_list(unique_products)



def remove_duplicates(products_list):
    """
        Удаляет повторяющиеся товары из списка, ориентируясь на уникальную ссылку (URL) товара.

        Аргументы (Args):
            products_list (list[dict]): Список всех найденных товаров (с возможными дублями).
                                        Берется из объединенного массива после парсинга всех страниц.

        Возвращает (Returns):
            list[dict]: Список, содержащий только уникальные товары. Каждый товар остается
                        в одном экземпляре (обычно из той категории, которая была спаршена первой).

        Особенности (Notes):
            - Для отслеживания дубликатов используется структура `set` (множество), что обеспечивает
              мгновенную проверку наличия ссылки и высокую скорость работы при больших объемах данных.
            - Выводит в консоль подробную статистику: сколько товаров было до очистки, сколько осталось
              и точное количество удаленных копий.

        Пример использования:
            clean_data = remove_duplicates(all_found_products)
    """

    seen_links = set()
    unique_products = []

    for item in products_list:
        link = item.get('link')

        # Если ссылка еще не встречалась — добавляем товар в результат
        if link not in seen_links:
            unique_products.append(item)
            seen_links.add(link)

    initial_count = len(products_list)
    final_count = len(unique_products)

    print(f"🧹 Очистка завершена!")
    print(f"📊 Было товаров: {initial_count}")
    print(f"✨ Стало уникальных: {final_count}")
    print(f"🗑 Удалено дублей: {initial_count - final_count}")

    return unique_products

def print_price_list(products_list):
    """
    Сортирует список товаров по алфавиту и выводит их в консоль.

    Аргументы (Args):
        products_list (list[dict]): Список товаров из итогового JSON.
                                    Ожидаются ключи 'name' и 'price'.
    """
    # 1. Сортировка по названию (А-Я)
    # Используем .lower(), чтобы 'апельсин' не оказался после 'Яблока'
    sorted_items = sorted(
        products_list,
        key=lambda x: x['name'].lower()
    )

    # 2. Шапка
    print("\n" + "═" * 70)
    print(f"{'НАИМЕНОВАНИЕ ТОВАРА':<50} | {'ЦЕНА':<15}")
    print("─" * 70)

    # 3. Вывод строк
    for item in sorted_items:
        name = item['name']
        # Если название слишком длинное, обрезаем его для красоты таблицы
        display_name = (name[:47] + '..') if len(name) > 47 else name

        price = f"{item['price']} грн"

        print(f"{display_name:<50} | {price:<15}")

    print("═" * 70)
    print(f"📊 Итого в прайсе: {len(products_list)} позиций.")




# ==========================================
# СОХРАНЕНИЕ В БАЗУ ДАННЫХ
# ==========================================


def init_db(db_name="atb_market.db"):
    """Инициализирует базу данных с поддержкой разных цен для разных магазинов.

    Создает структуру, где цена привязана к связке (Магазин + Товар),
    а не к самому товару.

    Args:
        db_name: Имя файла базы данных.

    Returns:
        sqlite3.Connection: Объект соединения.
    """
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # 1. МАГАЗИНЫ (без изменений)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS stores (
            id TEXT PRIMARY KEY,
            city TEXT,
            address TEXT,
            store_num TEXT,
            lat TEXT,
            lng TEXT,
            worktime TEXT
        )
    ''')

    # 2. ПРОДУКТЫ (Убрали цену отсюда! Тут только общая инфо)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            name TEXT,
            link TEXT UNIQUE
        )
    ''')

    # 3. СВЯЗЬ + ЦЕНЫ (Вся финансовая инфа переехала сюда)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS store_products (
            store_id TEXT,
            product_id INTEGER,
            price REAL,          -- Цена именно в этом магазине
            old_price REAL,      -- Старая цена именно в этом магазине
            is_promo INTEGER,    -- Акция именно в этом магазине
            discount TEXT,       -- Скидка именно в этом магазине
            PRIMARY KEY (store_id, product_id),
            FOREIGN KEY (store_id) REFERENCES stores (id),
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')

    conn.commit()
    return conn


def fill_db_from_json(conn, city_name, store_data, products_list):
    """Заполняет БД, корректно распределяя общую инфо о товаре и его локальную цену.

    Args:
        conn: Соединение с БД.
        city_name: Город.
        store_data: Данные магазина.
        products_list: Список товаров с ценами.
    """
    cursor = conn.cursor()

    # 1. Магазин
    cursor.execute('''
        INSERT OR REPLACE INTO stores (id, city, address, store_num, lat, lng, worktime)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        store_data['id'], city_name, store_data['address'],
        store_data['store_num'], store_data['lat'], store_data['lng'],
        store_data['worktime']
    ))

    for p in products_list:
        # 2. Товар (Только общие данные).
        # Если товар уже есть (совпал link) — ничего не меняем.
        cursor.execute('''
            INSERT OR IGNORE INTO products (category, name, link)
            VALUES (?, ?, ?)
        ''', (p['category'], p['name'], p['link']))

        # Узнаем ID товара (он либо только что создался, либо уже был)
        cursor.execute('SELECT id FROM products WHERE link = ?', (p['link'],))
        row = cursor.fetchone()

        if row:
            p_id = row[0]

            # 3. Ценник (Записываем цену в таблицу связей)
            # INSERT OR REPLACE обновит цену, если мы снова парсим этот же магазин
            cursor.execute('''
                INSERT OR REPLACE INTO store_products 
                (store_id, product_id, price, old_price, is_promo, discount)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                store_data['id'],
                p_id,
                p['price'],
                p.get('old_price'),
                1 if p['is_promo'] else 0,
                p.get('discount')
            ))

    conn.commit()

# 3. ГЛАВНЫЙ ЦИКЛ ПЕРЕНОСА ИЗ ФАЙЛОВ В БАЗУ
def migrate_all_data(stores_json_path):
    """
        Оркестратор миграции данных из локальных JSON-файлов в SQLite.

        Читает мастер-файл магазинов, сопоставляет их с файлами продуктов
        и выполняет последовательную загрузку в базу данных.

        Args:
            stores_json_path: Путь к JSON-файлу со списком городов и магазинов.
    """
    conn = init_db()

    with open(stores_json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        # Если данные приходят списком городов или одним объектом
        cities = data if isinstance(data, list) else [data]

    for city_obj in cities:
        city_name = city_obj.get('city')
        for store in city_obj['stores']:
            file_name = f"atb_products_store_{store['id']}_unique.json"

            if os.path.exists(file_name):
                with open(file_name, 'r', encoding='utf-8') as pf:
                    products = json.load(pf)
                fill_db_from_json(conn, city_name, store, products)
                print(f"✅ Добавлен: {city_name} - {store['address']}")

    conn.close()




def main():


    print("🚀 ЗАПУСК ПОЛНОГО ЦИКЛА СБОРА ДАННЫХ АТБ\n")

    # --- ЭТАП 1: ВХОД И ПРОВЕРКА ДОСТУПА ---
    # Функция использует твои статичные HEADERS для обхода Cloudflare
    if not check_and_save_main_page(home_url, HEADERS):
        print("🛑 Остановка: Сайт заблокировал доступ. Обнови куки!")
        return


    # # --- ЭТАП 2: СБОР СТРУКТУРЫ ГОРОДОВ ---
    # # Извлекаем города из только что скачанного CATALOG_FILE



    cities = extract_cities_from_html(CATALOG_FILE)
    if cities:
        # Сохраняем результат функции в файл
        with open(CITIES_FILE, 'w', encoding='utf-8') as f:
            json.dump(cities, f, ensure_ascii=False, indent=4)
        print(f"✅ База городов обновлена ({len(cities)} шт.)")



    # --- ЭТАП 3: СБОР БАЗЫ МАГАЗИНОВ (АДРЕСА + КООРДИНАТЫ) ---
    # Запрашиваем API по каждому городу и объединяем данные
    #
    all_data_by_cities = fetch_all_stores_by_cities(CITIES_FILE, HEADERS)

    full_list = []
    for city_data in all_data_by_cities:
        name_of_city = city_data['city']  # Берем название города

        for store in city_data['stores']:

            store['city_name'] = name_of_city

            full_list.append(store)

    with open(STORES_FILE, 'w', encoding='utf-8') as f:
        json.dump({"stores": full_list}, f, ensure_ascii=False, indent=4)



    # --- ЭТАП 4: РАБОТА С ФАЙЛОМ ---

    with open(TEST_STORES_FILE, 'r', encoding='utf-8') as f:
        final_data = json.load(f)

    # Берём магазины прямо из джейсона и пускаем в работу
    # 1. Выкачиваем HTML
    download_all_stores_data(final_data['stores'], CATALOG_FILE, home_url)

    # 2. Парсим локальные файлы
    print("\n🔍 Начинаем парсинг локальных файлов по магазинам...")
    process_all_stores_folders(final_data['stores'], CATALOG_FILE, home_url)

    migrate_all_data("for_test_stores.json")  # всё из джейсона переносим БД





main()













