from stats import get_num_words_string
from stats import get_word_counts
from stats import get_dict
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    num = get_num_words_string(sys.argv[1])

    with open(sys.argv[1]) as f:
        content = f.read()  
        counts = get_word_counts(content)
    
        sorted_counts = get_dict(counts)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {sys.argv[1]}...")
        print("----------- Word Count ----------")
        print(num)
        print("--------- Character Count -------")
        for char, count in sorted_counts:
            print(f"{char}: {count}")
        print("============= END ===============")

main()