import re


def word_count(text: str) -> dict:
    # convert the text to lower
    clean_text = text.lower()

    # strip off the !?., from the edges
    clean_text = re.sub(r"[?!.,]", "", clean_text)

    # split by whitespace and create a list
    word_list = clean_text.split()

    # count words and return the dict
    word_count = {}
    for w in word_list:
        word_count[w] = word_count.get(w, 0) + 1

    return word_count


def find_duplicates(items: list[int]) -> set:
    item_map = {}
    item_set = set()
    for i in items:
        count = item_map.get(i, 0) + 1
        item_map[i] = count
        if count > 1:
            item_set.add(i)

    return item_set


def group_by_length(words: list[str]) -> dict:
    word_map = {}
    for s in words:
        l = len(s)
        if l > 0:
            word_map.setdefault(l, []).append(s)

    return word_map
