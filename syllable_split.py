from typing import Generator
from unidecode import unidecode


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
            ):  # Regra 1: Consoante -> "Semiconsoante" -> Vogal
                if i > 1:
                    split_points.add(i - 1)
                continue

            #  Regra 2: Consoante -> Vogal
            split_points.add(i)
            continue

        if raw_word[i] == raw_word[i - 1]:  # Regra 3: Letra -> Mesma letra
            split_points.add(i)
            continue

        if (
            raw_word[i - 1] in vowels and word[i] in accented_vowels
        ):  # Regra 4: Vogal -> Vogal acentuada
            split_points.add(i)
            continue

        if (
            word[i - 1] in open_vowels and word[i] in open_vowels
        ):  # Regra 5: Letra aberta -> Letra aberta
            split_points.add(i)
            continue

        if raw_word[i - 1] == "i" and raw_word[i] in vowels:  # Regra 6: I -> Vogal
            split_points.add(i)
            continue

        if (
            i > 1
            and raw_word[i - 2] not in "qg"
            and raw_word[i - 1] in closed_vowels
            and raw_word[i] in closed_vowels
        ):  # Regra 7: Vogal fechada -> Vogal fechada
            split_points.add(i)
            continue

    split_points = sorted(list(split_points))

    pointer = 0
    for split_point in split_points:
        yield word[pointer:split_point]
        pointer = split_point
    yield word[pointer:]
