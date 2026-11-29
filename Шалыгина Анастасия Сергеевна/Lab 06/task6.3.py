#!/usr/bin/env python3

import argparse

ALLOWED_NUMBERS = set("0123456789")

def is_valid_date(data_string):
    """
    Проверяет, является ли строка корректной датой в формате YYYY-MM-DD

    :param data_string: Строка с датой для проверки
    :return: True, если дата корректна, иначе False
    """
    parts = data_string.split('-')

    if len(parts) != 3:
        return False

    year_str, month_str, day_str = parts

    if not all (char in ALLOWED_NUMBERS for char in month_str):
        return False
    if not all (char in ALLOWED_NUMBERS for char in day_str):
        return False
    if not all (char in ALLOWED_NUMBERS for char in year_str):
        return False

    if len(year_str) != 4 or len(day_str) != 2 or len(month_str) != 2:
        return False

    year = int(year_str)
    month = int(month_str)
    day = int(day_str)

    if month < 1 or month > 12 or day < 1 or day > 31 or year < 0:
        return False

    return True

def find_lines_with_data(text, search_date):
    """
    Находит все строки текста, содержащие указанную дату

    :param text: Исходный текст для поиска
    :param search_date: Дата в формате YYYY-MM-DD
    :return: Список строк, в которых найдена дата
    """
    text_lines = text.splitlines()
    result_lines = []

    for current_lines in text_lines:
        if search_date in current_lines.split():
            result_lines.append(current_lines)
    return result_lines

if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск даты в файле',
        description= 'Программа для поиска строк с указанной датой в файле',
        epilog='Пример: python task6.3.py 2026-09-25 -i input.txt -o result.txt'
    )

    parser.add_argument(
        'date',
        type = str,
        help = 'Дата для поиска в формате YYYY-MM-DD'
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
        help = 'Путь к выходному файлу для сохранения результата (если не указан - вывод в терминал)'
    )

    args = parser.parse_args()

    if not is_valid_date(args.date):
        print(f"Ошибка! Дата '{args.date}' указана в неверном формате!! Используйте формат YYYY-MM-DD")
        exit()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!! Входной файл {args.input} не найден!!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    found_lines = find_lines_with_data(content, args.date)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for line in found_lines:
                    f.write(line + '\n')
            print(f"Найдено строк: {len(found_lines)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()

    else:
        print(f"Найдено строк: {len(found_lines)}")
        if found_lines:
            print('\n Список строк:')
            for line in found_lines:
                print(line)
