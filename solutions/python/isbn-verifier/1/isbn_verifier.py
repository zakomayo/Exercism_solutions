def is_valid(isbn):
    cleaned = isbn.replace("-","")

    if len(cleaned) != 10:
        return False
    if not cleaned[:9].isdigit():
        return False
    if not (cleaned[9].isdigit() or cleaned[9] == 'X'):
        return False

    digits = [int(ch) for ch in cleaned[:9]]
    last_digit = 10 if cleaned[9] == 'X' else int(cleaned[9])
    digits.append(last_digit)

    total = sum(d * (10 - i) for i, d in enumerate(digits))

    return total % 11 == 0