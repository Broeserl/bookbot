import sys
from stats import count_words_in_string, count_symbols_in_string, temp

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return file_contents
    return ""

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    input_path = sys.argv[1]
    text = get_book_text(input_path)
    count_words = count_words_in_string(text)
    count_symbols = count_symbols_in_string(text)
    result_list_dict = temp(count_symbols)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {input_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words} total words")
    print("--------- Character Count -------")
    for ele in result_list_dict:
        if ele["char"].isalpha():
            print(f"{ele["char"]}: {ele["num"]}")
    print("============= END ===============")

main()
