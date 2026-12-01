import heapq


def top_n_words(text, n) -> list[(str, int)]:
    if not text:
        return []

    if n < 1:
        raise ValueError

    clean_text_words = text.lower().split()
    clean_word_count = {}

    for w in clean_text_words:
        clean_word_count[w] = clean_word_count.get(w, 0) + 1

    return sorted(clean_word_count.items(), key=lambda w: (-w[1], w[0]))[:n]


def is_anagram(a, b):
    if not a or not b:
        return False

    clean_a = a.strip().lower()
    clean_b = b.strip().lower()

    if not clean_a or not clean_b:
        return False

    if len(clean_a) != len(clean_b):
        return False

    return sorted(clean_a) == sorted(clean_b)

    # alphabets = "abcdefghijklmnopqrstuvwxyz"
    # clean_a_char_count = {}
    # for c in clean_a:
    #     clean_a_char_count[c] = clean_a_char_count.get(c, 0) + 1

    # clean_b_char_count = {}
    # for c in clean_b:
    #     clean_b_char_count[c] = clean_b_char_count.get(c, 0) + 1

    # for c in alphabets:
    #     if c in clean_a_char_count:
    #         char_count_a = clean_a_char_count.get(c)
    #         char_count_b = clean_b_char_count.get(c, 0)

    #         if char_count_a != char_count_b:
    #             return False

    # return True


def chunk(items, size):
    # unhappy path
    # if not items:
    #     return []

    # if size < 1:
    #     raise ValueError

    # if size > len(items):
    #     return [items]

    # # happy path
    # start_idx = 0
    # chunked_items = []
    # while start_idx + size < len(items):
    #     chunk_list = items[start_idx : start_idx + size]
    #     chunked_items.append(chunk_list)
    #     start_idx += size

    # if items[start_idx:]:
    #     chunked_items.append(items[start_idx:])

    # return chunked_items

    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


# if __name__ == "__main__":
#     text = "the cat and the hat and the bat"
#     res = top_n_words(text, 2)

#     print(res)
