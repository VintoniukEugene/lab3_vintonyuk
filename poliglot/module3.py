from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == 'auto':
            translated = GoogleTranslator(source='auto', target=dest).translate(text)
        else:
            translated = GoogleTranslator(source=scr, target=dest).translate(text)
        return translated
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)
        if set == "lang":
            return lang
        elif set == "confidence":
             probs = detect_langs(text)
             return str(probs[0].prob)
        else:
             probs = detect_langs(text)
             return f"Language: {lang}, Confidence: {probs[0].prob}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    # Отримуємо список підтримуваних мов
    supported = GoogleTranslator().get_supported_languages(as_dict=True)
    lang = lang.lower()
    
    # Пошук за кодом
    if lang in supported.values():
        for name, code in supported.items():
            if code == lang:
                return name.title()
    
    # Пошук за назвою
    if lang in supported.keys():
        return supported[lang]
        
    return "Error: Language not found"

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        supported = GoogleTranslator().get_supported_languages(as_dict=True)
        
        header = f"{'N':<3} {'ISO-639':<10} {'Language':<20}"
        if text:
            header += f" {'Translation':<30}"
        
        output_lines = [header, "-" * len(header)]
        
        count = 1
        for name, code in list(supported.items())[:10]:
            line = f"{count:<3} {code:<10} {name.title():<20}"
            if text:
                trans = GoogleTranslator(source='auto', target=code).translate(text)
                line += f" {trans:<30}"
            output_lines.append(line)
            count += 1
            
        result_text = "\n".join(output_lines)
        
        if out == "file":
            with open("languages_list_mod3.txt", "w", encoding="utf-8") as f:
                f.write(result_text)
            print("Ok (written to file)")
            return "Ok"
        else:
            print(result_text)
            return "Ok"
    except Exception as e:
        return f"Error: {e}"