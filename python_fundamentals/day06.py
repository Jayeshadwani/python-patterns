def average(*numbers):
    # *numbers gives a tuple of arguments
    nbr_list = numbers[0]
    # print(numbers)

    if nbr_list:
        den = len(nbr_list)
        num = sum(nbr_list)

        return num / den

    return None


def build_url(base, *parts, **params):
    # *parts gives a tuple of positional args
    # **params gives a dict of keyword kwargs

    clean_parts = []

    for p in parts:
        clean_p = p.replace(
            "/", ""
        )  # removes all occurences of trailing or leading slashes
        clean_parts.append(clean_p)

    # clean_base = base.replace("/", "")
    clean_base = base.removeprefix("/")
    clean_base = base.removesuffix("/")

    url_with_parts = "/".join([clean_base, "/".join(clean_parts)])

    if len(params):
        params_list = [f"{key}={value}" for key, value in sorted(params.items())]
        params_str = "&".join(params_list)
        return url_with_parts + "?" + params_str

    return url_with_parts


def append_to(item, items=None):
    if items == None:
        items = []
    items.append(item)

    return items
