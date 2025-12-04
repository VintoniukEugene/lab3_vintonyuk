from poliglot import module1

def main():
    print("---------------------------------------")
    print("--- Демонстрація модуля 1 (GoogleTrans Sync) ---")
    print("---------------------------------------")
    
    text = "Слава Україні!"
    lang = "en"
    
    print(f"Оригінальний текст: {text}")
    
    # 1. Переклад
    trans_res = module1.TransLate(text, 'auto', lang)
    print(f"Переклад ({lang}): {trans_res}")
    
    # 2. Визначення мови
    detect_res = module1.LangDetect(text)
    print(f"Визначення мови: {detect_res}")
    
    # 3. Код мови
    print(f"Код мови 'Ukrainian': {module1.CodeLang('Ukrainian')}")
    
    # 4. Список мов
    print("\n--- Таблиця мов ---")
    module1.LanguageList("screen", text)

if __name__ == "__main__":
    main()