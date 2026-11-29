#!/usr/bin/env python3

import argparse

MIN_DOMAIN_SUFFIX_LEN = 2
ALLOWED_DOMAIN_SYMBOLS = set("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM0123456789")
ALLOWED_LETTERS = set("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM")
ALLOWED_LOCAL_SYMBOLS = set("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM0123456789._%+-")
SYMBOLS_TO_STRIP = ".,!?;:()[]{}\"'<>—\n\r\t"

def is_valid_email(email_address):
    """
    Проверяет, является ли строка корректным email-адресом

    :param email_address: Строка для проверки
    :return: True, если адрес корректный, иначе False
    """
    if '@' not in email_address:
        return False

    parts = email_address.split('@')
    if len(parts) != 2:
        return False

    local_parts, domain = parts

    if not local_parts:
        return False

    if not all (char in ALLOWED_LOCAL_SYMBOLS for char in local_parts):
        return False
    if '.' not in domain:
        return False

    domain_parts = domain.split('.')

    if any(part == '' for part in domain_parts):
        return False

    domain_suffix = domain_parts[-1]

    if len(domain_suffix) < MIN_DOMAIN_SUFFIX_LEN:
        return False

    if not all (char in ALLOWED_LETTERS for char in domain_suffix):
        return False


    for part in domain_parts[:-1]:
        if not all (char in ALLOWED_DOMAIN_SYMBOLS for char in part):
            return False

    return True

def find_emails(text):
    """
    Находит все email-адреса в тексте

    :param text: Исходный текст для поиска
    :return: Список найденных email-дресов
    """
    words = text.split()
    found_emails = []
    for word in words:
        cleaned = word.strip(SYMBOLS_TO_STRIP)
        if not cleaned:
            continue

        if is_valid_email(cleaned):
            found_emails.append(cleaned)
    return found_emails


if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск email',
        description = 'Программа для извлечения email-адресов из текстового файла',
        epilog = 'Пример: python task6.1.py -i input.txt -o emails.txt',
    )

    parser.add_argument(
        '-i', '--input',
        type = str,
        required = True,
        help = 'Путь к входному файлу'
    )
    parser.add_argument(
        '-o', '--output',
        type = str,
        default = None,
        help = "Путь к выходному файлу для сохранения email (если не указан - вывод в терминал)"
    )

    args = parser.parse_args()
    try:
        with open(args.input, 'r',  encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!!! Входной файл '{args.input}' не найден!!!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    emails = find_emails(content)

    if args.output:
        try:
            with open(args.output, 'w',  encoding='utf-8') as f:
                for email in emails:
                    f.write(email + '\n')
            print(f"Найдено email-адресов: {len(emails)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()
    else:
        print(f"Найдено email-адресов: {len(emails)}")
        if emails:
            print('\n Список email:')
            for email in emails:
                print(email)
