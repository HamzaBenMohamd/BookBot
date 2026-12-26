def word_count(file_contents: str) -> int:
    return len(file_contents.split())

def count_characters(file_contents: str) -> dict[str, int]:
    characters = {}
    for line in file_contents:
        for char in line.lower():
            characters[char] = characters.get(char, 0) + 1
    return characters

def sort_on(character: tuple[str, int]) -> int:
    return character[1]

def chars_dict_to_sorted_list(chars_dic: dict[str, int]) -> list[tuple[str, int]]:
    chars_list = list(chars_dic.items())
    return sorted(chars_list, reverse=True, key=sort_on)
