from rich import print # Библиотека для красивого вывода
from time import sleep

# Текст песни
# line - текст строки, word_delay - время между буквами, after_delay - время после строки
text_song = [
    { "line": "Хэй!", "word_delay": 0.022, "after_delay": 0.2 },
    { "line": "Я объебошился клеем", "word_delay": 0.057, "after_delay": 0.08 },
    { "line": "Занюхал дорожку, наелся таблеток", "word_delay": 0.057, "after_delay": 0.08 },
    { "line": "Я ебанутый на голову, а", "word_delay": 0.057, "after_delay": 0.08 },
    { "line": "Самый прикольный среди малолеток", "word_delay": 0.057, "after_delay": 0.08 },
    { "line": "Мы рисовали в подъезде", "word_delay": 0.057, "after_delay": 0.08 },
    { "line": "То ли пентаграмму, то ли твою маму", "word_delay": 0.057, "after_delay": 0.08 },
    
    { "line": "Что это за черный тип", "word_delay": 0.047, "after_delay": 0.08 },
    { "line": "Рядом с тобой, чувак?", "word_delay": 0.047, "after_delay": 0.08 },
    { "line": "Мэнчик, не парься — это Барак Обама", "word_delay": 0.045, "after_delay": 0.55 },
    
    { "line": "\nДжинсовка Levi's, йоу! Totally Spies, йоу!", "word_delay": 0.055, "after_delay": 0.4 },
    { "line": "Где мои деньги?!", "word_delay": 0.065, "after_delay": 0.1 },
    { "line": "Где мои деньги,", "word_delay": 0.065, "after_delay": 0.1 },
    { "line": "Грёбаный сукин сын Oliver Sykes?!", "word_delay": 0.065, "after_delay": 0.1 },
    { "line": "Дома закончился крэк", "word_delay": 0.065, "after_delay": 0.1 },
    { "line": "Я пойду прогуляюсь", "word_delay": 0.065, "after_delay": 0.1 },
    { "line": "С Miley Cyrus", "word_delay": 0.09, "after_delay": 0.5 },
    { "line": "Miley Cyrus", "word_delay": 0.09, "after_delay": 0.5 },
    
    { "line": "\n♫♫♫", "word_delay": 0.3, "after_delay": 30 },
]

# Метод для вывода текста
def sing():
    sleep(3)

    for i, line in enumerate(text_song):
        for word in line["line"]:
            print(f"[bold purple]{word}[/bold purple]", end='', flush=True)
            sleep(line["word_delay"])

        print()
        sleep(line["after_delay"])

if (__name__ == "__main__"):
    sing()