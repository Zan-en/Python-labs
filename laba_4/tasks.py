import re


def count_vowels(text):
    vowels = set("aeiouаеёиоуыэюя")
    return sum(1 for ch in text.lower() if ch in vowels)


def find_common_elements(first, second):
    second_set = set(second)
    seen = set()
    result = []
    for item in first:
        if item in second_set and item not in seen:
            seen.add(item)
            result.append(item)
    return result


def is_prime(n):
    if not isinstance(n, int) or isinstance(n, bool) or n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_pangram(text, alphabet="abcdefghijklmnopqrstuvwxyz"):
    letters = {ch.lower() for ch in text if ch.isalpha()}
    required = {ch.lower() for ch in alphabet}
    return required.issubset(letters)


def group_by_length(words):
    grouped = {}
    for word in words:
        grouped.setdefault(len(word), []).append(word)
    return grouped


def compress_string(text):
    if not text:
        return ""
    parts = []
    count = 1
    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            count += 1
        else:
            parts.append(f"{text[i - 1]}{count}")
            count = 1
    parts.append(f"{text[-1]}{count}")
    compressed = "".join(parts)
    return compressed if len(compressed) < len(text) else text


def is_strong_password(password):
    if len(password) < 8:
        return False
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_special = any(not ch.isalnum() for ch in password)
    return has_upper and has_lower and has_digit and has_special


def flatten_list(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def word_frequency(text):
    counts = {}
    for raw_word in text.split():
        cleaned = raw_word.strip(".,!?;:\"'()[]{}-—").lower()
        if cleaned:
            counts[cleaned] = counts.get(cleaned, 0) + 1
    return counts


def divide_elements(values, divisor):
    if divisor == 0:
        raise ValueError("Делитель не должен быть равен нулю")
    return [value / divisor for value in values]