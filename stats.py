def get_num_words_string(path_to_file):
    with open(path_to_file) as f:
        content = f.read()
        num_words = len(content.split())
        return f"Found {num_words} total words"

def get_word_counts(content):
    char_dict = {}
    for char in content:
        lower_char = char.lower()
        if not lower_char.isalpha():
            continue
        char_dict[lower_char] = char_dict.get(lower_char, 0) + 1
    return char_dict

def get_dict(d):
    return sorted(d.items(), key=lambda kv: kv[1], reverse=True)

    