# транслитерация от кирилица на латиница по Закона за транслитерацията (2009)
import re

BG_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ж": "zh", "з": "z",
    "и": "i", "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p",
    "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "h", "ц": "ts", "ч": "ch",
    "ш": "sh", "щ": "sht", "ъ": "a", "ь": "y", "ю": "yu", "я": "ya",
}


def to_latin(text):
    text = re.sub(r"ия\b", "ia", text)
    result = ""

    for ch in text:
        if ch in BG_TO_LAT:
            result += BG_TO_LAT[ch]
        elif ch.lower() in BG_TO_LAT:
            result += BG_TO_LAT[ch.lower()].capitalize()
        else:
            result += ch

    return result