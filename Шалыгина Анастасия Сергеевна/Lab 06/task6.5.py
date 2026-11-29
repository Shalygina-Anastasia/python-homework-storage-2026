#!/usr/bin/env python3

import argparse

ALLOWED_DIGITS = set('0123456789')
ALLOWED_LETTERS = set('qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM')
ALLOWED_DOMAIN_CHARS = ALLOWED_DIGITS|ALLOWED_LETTERS|set('-')
URL_PREFIXES = ('http://', 'https://')
SYMBOLS_TO_STRIP = ".,!?;:()[]{}\"'<>—\n\r\t"
PHONE_FORMAT_FULL_LEN = len('+7XXXXXXXXXX')
PHONE_FORMAT_BRACKET_LEN = len('+7-(XXX)-XXX-XX-XX')
PHONE_FORMAT_CITY_LEN = len('XX-XX-XX')
PHONE_FORMAT_SHORT_LEN = len('XXXXXX')
VALID_MODES = ('digits', 'phones', 'domains', 'urls')

def find_digits(text):
    """
    Находит все последовательности цифр в тексте

    :param text: Исходный текст
    :return: Список найденных чисел
    """
    digits = []
    current = ""

    for char in text:
        if char in ALLOWED_DIGITS:
            current += char
        else:
            if current:
                digits.append(current)
                current = ""

    if current:
        digits.append(current)

    return digits

def is_phone_format_full(token):
    """
    Проверяет формат +7ХХХХХХХХХХ

    :param token: Строка для проверки
    :return: True, если формат совпадает
    """
    if len(token) != PHONE_FORMAT_FULL_LEN:
        return False

    if token[:2] != "+7":
        return False
    return all(char in ALLOWED_DIGITS for char in token[2:])

def is_phone_format_bracket(token):
    """
    Проверяет формат +7-(ХХХ)-ХХХ-ХХ-ХХ

    :param token: Строка для проверки
    :return: True, Если формат совпадает
    """

    if len(token) != PHONE_FORMAT_BRACKET_LEN:
        return False
    if token[:4] != "+7-(":
        return False
    if not all(char in ALLOWED_DIGITS for char in token[4:7]):
        return False
    if token[7:9] != ")-":
        return False
    if not all(char in ALLOWED_DIGITS for char in token[9:12]):
        return False
    if token[12] != "-":
        return False
    if not all(char in ALLOWED_DIGITS for char in token[13:15]):
        return False
    if token[15] != "-":
        return False
    if not all(char in ALLOWED_DIGITS for char in token[16:18]):
        return False

    return True

def is_phone_format_city(token):
    """
    Проверяет формат ХХ-ХХ-ХХ

    :param token: Строка для проверки
    :return: True, если формат совпадает
    """
    if len(token) != PHONE_FORMAT_CITY_LEN:
        return False
    if token[2] != "-" or token[5] != "-":
        return False
    parts = token.split("-")
    if len(parts) != 3:
        return False

    return all(len(part) ==2 and all(char in ALLOWED_DIGITS for char in part) for part in parts)

def is_phone_format_short(token):
    """
    Проверяет формат ХХХХХХ

    :param token: Строка для проверки
    :return: True, если формат совпадает
    """
    return len(token) == PHONE_FORMAT_SHORT_LEN and all(char in ALLOWED_DIGITS for char in token)

def find_phones(text):
    """
    Находит все телефоны в четырёх форматах

    :param text: Исходный текст
    :return: Словарь со списками телефонов по форматам
    """
    result = {
        'format_full': [],
        'format_bracket': [],
        'format_city': [],
        'format_short': []
    }

    tokens = text.split()
    for token in tokens:
        cleaned = token.strip(SYMBOLS_TO_STRIP)

        if not cleaned:
            continue
        if is_phone_format_full(cleaned):
            result['format_full'].append(cleaned)
        elif is_phone_format_bracket(cleaned):
            result['format_bracket'].append(cleaned)
        elif is_phone_format_city(cleaned):
            result['format_city'].append(cleaned)
        elif is_phone_format_short(cleaned):
            result['format_short'].append(cleaned)
    return result

def is_domain(token):
    """
    Проверяет, является ли токен доменным именем

    :param token: Строка для проверки
    :return: True, если токен похож на домен
    """
    if '.' not in token:
        return False
    parts = token.split('.')
    if len(parts) < 2:
        return False
    if any(p == '' for p in parts):
        return False

    tld = parts[-1]
    if len(tld) < 2:
        return False
    if not all(char in ALLOWED_LETTERS for char in tld):
        return False
    for p in parts[:-1]:
        if not all(char in ALLOWED_DOMAIN_CHARS for char in p):
            return False
    return True

def find_domains(text):
    """
    Находит все доменные имена в тексте

    :param text: Исходный текст
    :return: Список найденных доменов
    """
    domains = []
    tokens = text.split()
    for token in tokens:
        cleaned = token.strip(SYMBOLS_TO_STRIP)
        if cleaned and is_domain(cleaned):
            domains.append(cleaned)
    return domains

def is_url(token):
    """
    Проверяет, является ли токен ссылкой

    :param token: Строка для проверки
    :return: True, если токен начинается с http:// или https://
    """
    for prefix in URL_PREFIXES:
        if token.startswith(prefix):
            if len(token) > len(prefix):
                return True
    return False

def find_urls(text):
    """
    Находит все URL-ссылки в тексте

    :param text: Исходный текст
    :return: Список найденных ссылок
    """
    urls = []
    tokens = text.split()
    for token in tokens:
        cleaned = token.strip(SYMBOLS_TO_STRIP)
        if cleaned and is_url(cleaned):
            urls.append(cleaned)
    return urls

if __name__ == '__main__':
    parser = argparse.ArgumentParser(
        prog ='Поиск данных в файле',
        description= 'программа для поиска чисел, телефонов, доменов и ссылок в текстовом файле',
        epilog= 'Пример: python task6.5.py phones -i input.txt -o result.txt'
    )

    parser.add_argument(
        'mode',
        type = str,
        choices= VALID_MODES,
        help ='Режим поиска: digits, phones, domain или urls'
    )
    parser.add_argument(
        '-i', '--input',
        type = str,
        required= True,
        help = 'Путь к входному файлу'
    )
    parser.add_argument(
        '-o', '--output',
        type = str,
        default = None,
        help ='Путь к выходному файлу (если не указан - вывод в терминал)'
    )
    args = parser.parse_args()

    try:
        with open(args.input, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка! Входной файл '{args.input}' не найден!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    if args.mode == 'digits':
        results = find_digits(content)
    elif args.mode == 'phones':
        results = find_phones(content)
    elif args.mode == 'domains':
        results = find_domains(content)
    elif args.mode == 'urls':
        results = find_urls(content)
    else:
        print(f"Ошибка! Неизвестный режим: {args.mode}")
        exit()

    if args.mode == "phones":
        total_count = sum(len(v) for v in results.values())
    else:
        total_count = len(results)

    if args.output:
        if args.mode == 'phones':
            flat_result = []
            for values in results.values():
                flat_result.extend(values)
        else:
            flat_result = results

        try:
            with open(args.output, 'w') as f:
                for values in flat_result:
                    f.write(values + '\n')
            print(f"Найдено значений: {total_count}")
            print(f"Результат сохранен в файл: '{args.output}'")
        except Exception as e:
            print(f"Ошибка при записи в файл: '{args.output}': {e}")
            exit()
    else:
        print(f"\n Режим: {args.mode}")
        if args.mode == 'phones':
            format_names = {
                "format_full": "+7XXXXXXXXXX",
                "format_bracket": "+7-(XXX)-XXX-XX-XX",
                "format_city": "XX-XX-XX",
                "format_short": "XXXXXX"
            }
            for key, label in format_names.items():
                count = len(results[key])
                print(f"Формат {label}: найдено {count}")
                for value in results[key]:
                    print(f"{value}")
        else:
            print(f"Найдено значений: {total_count}")
            for value in results:
                print(f"{value}")
        print(f"\n Итого найдено значений: '{total_count}'")
