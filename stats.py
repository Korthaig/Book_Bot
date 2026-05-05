def get_num_words(text):
    results = text.split()
    word_count = 0
    for result in results:
        word_count += 1
    return word_count

def get_chars_dict(text):
    results = text.lower()
    char_count = {}
    for char in results:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def sort_on(items):
    return items["num"]

def get_sorted_dicts(char_count):
    single_dicts = [{"char": k, "num": v} for k, v in char_count.items()]
    single_dicts.sort(reverse=True, key=sort_on)
    return single_dicts