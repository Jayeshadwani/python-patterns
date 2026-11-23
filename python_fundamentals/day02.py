def is_palindrome(text):
    return text[::-1].lower() == text.lower()


def reverse_words(sentence):
    splitted_list = sentence.split()[::-1]
    return " ".join(splitted_list)


def format_price(amount, currency="INR"):
    return f"{currency} {amount:,.2f}"
