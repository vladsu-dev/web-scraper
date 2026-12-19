# Web Scraper

[![Tests](https://github.com/vladsu-dev/web-scraper/actions/workflows/tests.yml/badge.svg)](https://github.com/vladsu-dev/web-scraper/actions/workflows/tests.yml)

Консольный скрапер на Python, который собирает описания книг с рейтингом **Five stars** из каталога [books.toscrape.com](http://books.toscrape.com/).

## Что делает

1. Загружает первую страницу каталога и находит книги с рейтингом `Five`.
2. Переходит на страницу каждой такой книги.
3. Достаёт описание из блока `#product_description`.
4. Сохраняет текст в файл `<Название_книги>.txt` в текущей папке: пунктуация удаляется, пробелы заменяются на `_`.

## Стек

- Python 3.10+
- [requests](https://requests.readthedocs.io/) — HTTP-запросы
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) — разбор HTML

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scraper.py
```

Пример вывода:

```text
Saved books:  ['Sapiens_A_Brief_History_of_Humankind.txt', 'Set_Me_Free.txt', 'Scott_Pilgrims_Precious_Little_Life_Scott_Pilgrim_1.txt', 'Rip_it_Up_and_Start_Again.txt']
```

После запуска в текущей директории появятся четыре текстовых файла с описаниями. Сайт для упражнения стабилен, но сам скрипт рассчитан именно на его разметку.

## Структура

```text
web-scraper/
├── scraper.py            # загрузка каталога, фильтр по рейтингу, сохранение описаний
├── tests/test_scraper.py # юнит-тесты формирования имени файла и извлечения описания
└── requirements.txt
```

## Тесты

Юнит-тесты не обращаются к сети: проверяются `make_filename()` и `get_description()` на локальном HTML.

```bash
python -m unittest discover -s tests -v
```

## Чему научился

- работать с HTTP-запросами через `requests` и обрабатывать ошибки статуса;
- разбирать HTML через BeautifulSoup и искать элементы по классам, id и соседям;
- очищать пользовательские данные (заголовки) для безопасных имён файлов;
- разделять сетевую часть и чистые функции, чтобы их было легко тестировать.

Проект выполнен в рамках курса **Python Developer** на [Hyperskill](https://hyperskill.org/).

## Лицензия

[MIT](LICENSE) © 2026 Vladislav Subarev.
