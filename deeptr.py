from poliglot import module3

def main():
    print("---------------------------------------")
    print("--- Демонстрація модуля 3 (DeepTranslator) ---")
    print("---------------------------------------")
    
    text = "Доброго вечора, ми з України"
    lang = "de"
    
    print(f"Оригінальний текст: {text}")
    
    # 1. Переклад
    trans_res = module3.TransLate(text, 'auto', lang)
    print(f"Переклад ({lang}): {trans_res}")
    
    # 2. Визначення мови
    detect_res = module3.LangDetect(text)
    print(f"Визначення мови: {detect_res}")
    
    # 3. Код мови
    print(f"Код мови 'German': {module3.CodeLang('German')}")
    
    # 4. Список мов
    print("\n--- Таблиця мов (перші 10) ---")
    module3.LanguageList("screen", text)

if __name__ == "__main__":
    main()