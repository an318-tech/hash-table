def string_hash(s):
    """Возвращает хеш строки как сумму ASCII-кодов её символов."""
    return sum(ord(ch) for ch in s)
