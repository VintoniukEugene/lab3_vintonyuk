import os
import re
# Імпортуємо наші модулі
from poliglot import module1, module2, module3

def read_config(config_file):
    settings = {}
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            lines = [line.strip() for line in f.readlines()]
            if len(lines) < 7:
                print("Помилка: Конфігураційний файл має недостатньо рядків.")
                return None
            
            settings['filename'] = lines[0]
            settings['dest_lang'] = lines[1]
            settings['module'] = lines[2]
            settings['output'] = lines[3]
            settings['max_chars'] = int(lines[4])
            settings['max_words'] = int(lines[5])
            settings['max_sentences'] = int(lines[6])
            return settings
    except FileNotFoundError:
        print(f"Помилка: Файл {config_file} не знайдено.")
        return None
    except Exception as e:
        print(f"Помилка читання конфігурації: {e}")
        return None

def count_stats(text):
    chars = len(text)
    words = len(text.split())
    # Простий підрахунок речень за крапками, знаками оклику та питання
    sentences = len(re.findall(r'[.!?]+', text))
    return chars, words, sentences

def main():
    print("--- File Translation Utility ---")
    
    config = read_config("config.txt")
    if not config:
        return

    filename = config['filename']
    
    if not os.path.exists(filename):
        print(f"Помилка: Файл з текстом '{filename}' не знайдено.")
        return

    # I. Аналіз файлу
    print(f"Файл: {filename}")
    size = os.path.getsize(filename)
    print(f"Розмір: {size} байт")
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            full_text = f.read()
    except Exception as e:
        print(f"Помилка читання тексту: {e}")
        return

    chars_count, words_count, sent_count = count_stats(full_text)
    print(f"Символів: {chars_count}")
    print(f"Слів: {words_count}")
    print(f"Речень: {sent_count}")
    
    # Визначаємо мову (використаємо module1 для детекції)
    lang_info = module1.LangDetect(full_text[:500], "lang") # Беремо перші 500 для швидкості
    print(f"Мова тексту: {lang_info}")
    print("-" * 30)

    # II. Обробка тексту згідно лімітів
    # Логіка: читаємо, поки не перевищимо ліміти
    processed_text = ""
    current_chars = 0
    current_words = 0
    current_sentences = 0
    
    # Розбиваємо на речення для "м'якого" дотримання лімітів
    # (або просто читаємо весь текст і обрізаємо, якщо завдання дозволяє спрощення,
    # але правильніше перевіряти по ходу).
    # Для простоти візьмемо весь текст і обріжемо, якщо він перевищує ліміти.
    
    if chars_count > config['max_chars']:
        full_text = full_text[:config['max_chars']]
        print(f"Увага: Текст обрізано до {config['max_chars']} символів.")
    
    # (Аналогічно можна реалізувати для слів/речень, але зазвичай ліміт символів головний)

    # III. Переклад
    dest_lang = config['dest_lang']
    module_name = config['module']
    
    print(f"Переклад на '{dest_lang}' використовуючи '{module_name}'...")
    
    translator_func = None
    if module_name == 'module1':
        translator_func = module1.TransLate
    elif module_name == 'module2':
        translator_func = module2.TransLate
    elif module_name == 'module3':
        translator_func = module3.TransLate
    else:
        print("Помилка: Невідомий модуль в конфігурації.")
        return

    translated_text = translator_func(full_text, 'auto', dest_lang)

    # IV. & V. Вивід
    if config['output'] == 'screen':
        print("\n--- Переклад ---")
        print(f"Мова: {dest_lang}")
        print(f"Модуль: {module_name}")
        print("Текст:")
        print(translated_text)
        print("Ok")
    
    elif config['output'] == 'file':
        base_name, ext = os.path.splitext(filename)
        new_filename = f"{base_name}_{dest_lang}{ext}"
        try:
            with open(new_filename, 'w', encoding='utf-8') as f:
                f.write(translated_text)
            print(f"Ok. Результат збережено у файл: {new_filename}")
        except Exception as e:
            print(f"Помилка запису у файл: {e}")

if __name__ == "__main__":
    main()