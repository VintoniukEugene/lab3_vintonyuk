from poliglot import module2

def main():
    print("---------------------------------------")
    print("--- Демонстрація модуля 2 (GoogleTrans Legacy) ---")
    print("---------------------------------------")
    
    text = "Слава Україні!"
    lang = "en"
    
    print(f"Оригінальний текст: {text}")
    
    # 1. Переклад
    trans_res = module2.TransLate(text, 'auto', lang)
    print(f"Переклад ({lang}): {trans_res}")
    
    # 2. Визначення мови
    detect_res = module2.LangDetect(text)
    print(f"Визначення мови: {detect_res}")
    
    # 3. Код мови
    print(f"Код мови 'Ukrainian': {module2.CodeLang('Ukrainian')}")
    
    # 4. Список мов
    print("\n--- Таблиця мов ---")
    module2.LanguageList("screen", text)

if __name__ == "__main__":
    main()