import re


def slugify(text):
    # TODO: lowercase, runs of non-alphanumeric become one "-"; trim "-"
    # re.sub(pattern, repl, string, count=0, flags=0)
    if text:
        # removes characters excluding a-z,0-9, whitespaces and hyphens
        clean_text = re.sub(r"[^a-zA-Z0-9\s-]", "", text.lower())

        # remove multiple hyphens to single hyphen
        clean_text = re.sub(r"[-]+", "-", clean_text)

        return "-".join(clean_text.split())

    return ""


def count_words(text):
    if text:
        return len(text.strip().split())
    return 0
