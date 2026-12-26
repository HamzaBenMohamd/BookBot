import sys
from stats import word_count, count_characters, chars_dict_to_sorted_list

def print_report(path_to_file: str, word_count: int, sorted_chars: list[tuple[str, int]]):
    print("\n============ BOOKBOT ============")
    print(f"Analyzing book found at {path_to_file}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char, count in sorted_chars:
        if char.isalpha():
            print(f"{char}: {count}")
    print("============= END ===============")

def get_book_text(path_to_file: str) -> str:
    with open(path_to_file, "r", encoding="utf-8") as file:
        file_contents = file.read()
    return file_contents

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    FILE_PATH = sys.argv[1]
    file_contents = get_book_text(FILE_PATH)
    num_words = word_count(file_contents)
    sorted_chars = chars_dict_to_sorted_list(count_characters(file_contents))
    print_report(FILE_PATH, num_words, sorted_chars)

main()
