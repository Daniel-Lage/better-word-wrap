from unidecode import unidecode
from typing import Generator
import json

S_TESTING = "NONE"  # ALL, NONE, FAILURES

TARGET = "FILE"  # TERMINAL, FILE

if TARGET == "FILE":
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write("")
        pass


def my_print(*args, **kwargs):
    if TARGET == "TERMINAL":
        print(*args, **kwargs)
    elif TARGET == "FILE":
        with open("output.txt", "a", encoding="utf-8") as f:
            print(*args, **kwargs, file=f)


def syllable_split(word: str) -> Generator[str]:
    vowels = "aeiou"
    open_vowels = "aeo"
    closed_vowels = "iu"
    accented_vowels = "áéíóúâêîôû"
    weak_consonants = "rlh"  # Formam encontros consonantais ou digrafos.
    split_points = set()
    raw_word = unidecode(word.lower())
    length = len(raw_word)

    for i in range(1, length):

        if i < length - 1 and raw_word[i] not in vowels and raw_word[i + 1] in vowels:
            if (
                raw_word[i - 1] != raw_word[i]
                and raw_word[i - 1] not in vowels
                and raw_word[i] in weak_consonants
            ):  # Consoante -> "Semiconsoante" -> Vogal
                if i > 1:
                    if S_TESTING != "NONE":
                        my_print(
                            "Rule 3 at",
                            i - 1,
                            "in",
                            word,
                            "between",
                            raw_word[i - 2],
                            "and",
                            raw_word[i - 1],
                        )
                    split_points.add(i - 1)
                continue

            # Consoante -> Vogal
            if S_TESTING != "NONE":
                my_print(
                    "Rule 2 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

        if raw_word[i] == raw_word[i - 1]:  # Letra -> Mesma letra
            if S_TESTING != "NONE":
                my_print(
                    "Rule 1 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

        if (
            raw_word[i - 1] in vowels and word[i] in accented_vowels
        ):  # Vogal -> Vogal acentuada
            if S_TESTING != "NONE":
                my_print(
                    "Rule 4 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

        if (
            word[i - 1] in open_vowels and word[i] in open_vowels
        ):  # Letra aberta -> Letra aberta
            if S_TESTING != "NONE":
                my_print(
                    "Rule 5 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

        if raw_word[i - 1] == "i" and raw_word[i] in vowels:  # I -> Vogal
            if S_TESTING != "NONE":
                my_print(
                    "Rule 6 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

        if (
            i > 1
            and raw_word[i - 2] not in "qg"
            and raw_word[i - 1] in closed_vowels
            and raw_word[i] in closed_vowels
        ):  # Vogal fechada -> Vogal fechada
            if S_TESTING != "NONE":
                my_print(
                    "Rule 7 at",
                    i,
                    "in",
                    word,
                    "between",
                    raw_word[i - 1],
                    "and",
                    raw_word[i],
                )
            split_points.add(i)
            continue

    split_points = sorted(list(split_points))

    pointer = 0
    for split_point in split_points:
        yield word[pointer:split_point]
        pointer = split_point
    yield word[pointer:]


def text_wrap(text: str, line_length=120) -> Generator[str]:
    words = text.split()
    split_words = [syllable_split(x) for x in words]
    curr_line = ""
    for i, palavra in enumerate(
        split_words,
    ):
        for j, silaba in enumerate(palavra):
            if len(curr_line) + len(silaba) > line_length:
                if j > 0:
                    curr_line += "-"
                yield curr_line
                curr_line = silaba
            else:
                curr_line += silaba
        if i < len(split_words) - 1:
            curr_line += " "
    yield curr_line


def verify_word(word, target):
    global S_TESTING
    result = True
    syllables = list(syllable_split(word))
    for a, b in zip(syllables, target):
        if a != b:
            result = False

    my_print(word, "->", str(target))
    my_print(" " * len(word), "  ", syllables)
    my_print("SUCCESS" if result else "FAILURE")

    return result


def tests():
    successes = 0
    failures = 0
    data = {}
    with open("tests.json", encoding="utf-8") as f:
        data = json.load(f)
        for word, target in data.items():
            if S_TESTING == "ALL" or (
                S_TESTING == "FAILURES" and not target["success"]
            ):
                success = verify_word(word, target["syllables"])

                if success:
                    successes += 1
                    data[word]["success"] = True
                else:
                    failures += 1
                    data[word]["success"] = False

    with open("tests.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    my_print(successes, "acertos de", successes + failures, "testes")


def main():
    if S_TESTING != "NONE":
        tests()

    text = "Também andavam, entre eles, quatro ou cinco mulheres moças, nuas como eles, que não pareciam mal. Entre elas andava uma com uma coxa, do joelho até o quadril, e a nádega, toda tinta daquela tintura preta; e o resto, tudo da sua própria cor. Outra trazia ambos os joelhos, com as curvas assim tintas, e também os colos dos pés; e suas vergonhas tão nuas e com tanta inocência descobertas, que nisso não havia nenhuma vergonha. Também andava aí outra mulher moça com um menino ou menina ao colo, atado com um pano (não sei de quê) aos peitos, de modo que apenas as perninhas lhe apareciam. Mas as pernas da mãe e o resto não traziam pano algum."

    for line in text_wrap(text):
        my_print(line)


if __name__ == "__main__":
    main()
