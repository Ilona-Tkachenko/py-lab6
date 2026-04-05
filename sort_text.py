import re

UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LATIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def is_ukrainian_word(word: str) -> bool:
    word = word.lower()
    return any(char in UKRAINIAN_ALPHABET for char in word)


def custom_sort_key(word: str):
    clean_word = word.lower()

    if is_ukrainian_word(clean_word):
        group = 0
        alphabet = UKRAINIAN_ALPHABET
    else:
        group = 1
        alphabet = LATIN_ALPHABET

    letter_order = []
    for char in clean_word:
        if char in alphabet:
            letter_order.append(alphabet.index(char))
        else:
            letter_order.append(999)

    return (group, letter_order, clean_word)


def main():
    with open("input.txt", "r", encoding="utf-8") as file:
        text = file.read()

    print("Початковий текст:\n")
    print(text)

    words = re.findall(r"[A-Za-zА-Яа-яІіЇїЄєҐґ'’-]+", text)

    print("\nСписок слів:")
    print(words)

    sorted_words = sorted(words, key=custom_sort_key)

    print("\nВідсортований список слів:")
    print(sorted_words)


if __name__ == "__main__":
    main()