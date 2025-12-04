from googletrans import Translator, LANGUAGES

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translator = Translator()
        if scr == 'auto':
            result = translator.translate(text, dest=dest)
        else:
            result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        translator = Translator()
        result = translator.detect(text)
        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        else:
            return f"Language: {result.lang}, Confidence: {result.confidence}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].title()
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error: Language not found"

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        header = f"{'N':<3} {'ISO-639':<10} {'Language':<20}"
        if text:
            header += f" {'Translation':<30}"
        
        output_lines = [header, "-" * len(header)]
        
        translator = Translator()
        count = 1
        # Виводимо перші 10 мов
        for code, name in list(LANGUAGES.items())[:10]:
            line = f"{count:<3} {code:<10} {name.title():<20}"
            if text:
                trans = translator.translate(text, dest=code)
                line += f" {trans.text:<30}"
            output_lines.append(line)
            count += 1
            
        result_text = "\n".join(output_lines)
        
        if out == "file":
            with open("languages_list_mod1.txt", "w", encoding="utf-8") as f:
                f.write(result_text)
            print("Ok (written to file)")
            return "Ok"
        else:
            print(result_text)
            return "Ok"
    except Exception as e:
        return f"Error: {e}"