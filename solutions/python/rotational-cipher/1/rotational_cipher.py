def rotate(text, key):

    alphabet_lower = "abcdefghijklmnopqrstuvwxyz"
    alphabet_upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = []

    for char in text:
        if char in alphabet_lower:
            idx = alphabet_lower.index(char)
            new_idx = (idx + key) % 26
            result.append(alphabet_lower[new_idx])
        elif char in alphabet_upper:
            idx = alphabet_upper.index(char)
            new_idx = (idx + key) % 26
            result.append(alphabet_upper[new_idx])
        else:
            result.append(char) 

    return ''.join(result)

