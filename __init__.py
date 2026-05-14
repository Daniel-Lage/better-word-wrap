from typing import Generator

from print_target import OutputTo
from syllable_split import syllable_split


def better_word_wrap(text: str, line_length=120) -> Generator[str]:
    words = text.split()
    split_words = [syllable_split(word) for word in words]
    curr_line = ""

    for i, palavra in enumerate(
        split_words,
    ):
        for j, silaba in enumerate(palavra):
            if len(curr_line) + len(silaba) > line_length:
                if (
                    j > 0
                ):  # se a silaba continuaria uma palavra começada na linha anterior, adiciona um hifen
                    curr_line += "-"
                yield curr_line
                curr_line = silaba
            else:
                curr_line += silaba
        if i < len(split_words) - 1:
            curr_line += " "

    yield curr_line


class OutputTo:
    Terminal = "TERMINAL"
    File = "FILE"


OUTPUT_TO: OutputTo = OutputTo.Terminal


def main():
    text = "Vi abrir-se o olho amarelo sem brilho da criatura. Ela respirava com dificuldade, e um movimento convulsivo agitava seus membros. Como posso descrever minhas emoções ante aquela catástrofe, como descrever aquela ruína que eu, com esforço infinito e zelo, tentara transformar na forma mais excelsa?"

    output = list(better_word_wrap(text))
    print(len(output))

    if OUTPUT_TO == OutputTo.Terminal:
        for line in output:
            print(line)

    elif OUTPUT_TO == OutputTo.File:
        with open("output.txt", "w", encoding="utf-8") as f:
            f.write("")

        for line in output:
            with open("output.txt", "a", encoding="utf-8") as f:
                f.write(line)


if __name__ == "__main__":
    main()
