#!/usr/bin/env python3

import argparse

def find_all_matches(text, pattern):
    """
    Находит все точные совпадения паттерна в тексте

    :param text: Исходный текст для поиска
    :param pattern: Строковый паттерн для поиска
    :return: Список всех найденных совпадений
    """
    if not pattern:
        return []

    matches = []
    start_index = 0

    while True:
        index = text.find(pattern, start_index)
        if index == -1:
            break

        matches.append(pattern)
        start_index = index + 1

    return matches

if __name__ == '__main__':

    parser = argparse.ArgumentParser(
        prog = 'Поиск совпадений по паттерну',
        description= 'Программа для поиска всех совпадений с заданным паттерном в текстовом файле',
        epilog= 'Пример: python task6.4.py "псина" -i input.txt -o result.txt',
    )

    parser.add_argument(
        'pattern',
        type=str,
        help = 'Паттерн для поиска'
    )

    parser.add_argument(
        '-i', '--input',
        type=str,
        required = True,
        help = 'Путь к входному файлу'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        default= None,
        help = 'Путь к выходному файлу для сохранения результата (если не указан - вывод в терминал'
    )

    args = parser.parse_args()

    if not args.pattern:
        print("Ошибка!! Паттерн для поиска не может быть пустым")
        exit()

    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"Ошибка!! Входной файл '{args.input}' не найден!!")
        exit()
    except Exception as e:
        print(f"Ошибка при чтении файла '{args.input}': {e}")
        exit()

    found_matches = find_all_matches(content, args.pattern)

    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                for match in found_matches:
                    f.write(match + '\n')
            print(f"Найдено совпадений: {len(found_matches)}")
            print(f"Результат сохранен в файл: {args.output}")
        except Exception as e:
            print(f"Ошибка при записи в файл '{args.output}': {e}")
            exit()
    else:
        print(f"Найдено совпадений: {len(found_matches)}")
        if found_matches:
            print('\n Список совпадений:')
            for match in found_matches:
                print(match)
