import sys
from stats import get_num_words, get_chars_dict, get_sorted_dicts

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    text = get_book_text(path)

    num_words = get_num_words(text)

    char_count = get_chars_dict(text)

    sorted_dicts = get_sorted_dicts(char_count)

    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    for dicts in sorted_dicts:
        if dicts["char"].isalpha():
            print(f"{dicts['char']}: {dicts['num']}")
    print(f"============= END ===============")

main()

