def is_isogram(string):
    cleaned_string = ''
    for letter in string:
        if letter.isalpha():  # Check each character
            cleaned_string += letter.lower()  # Accumulate lowercase letters

    for pos in range(len(cleaned_string)):
        for next_pos in range(pos + 1, len(cleaned_string)):
            if cleaned_string[pos] == cleaned_string[next_pos]:
                return False
    return True