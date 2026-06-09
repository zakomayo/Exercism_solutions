def label(colors):
    color_codes = {
        "black": 0,
        "brown": 1,
        "red": 2,
        "orange": 3,
        "yellow": 4,
        "green": 5,
        "blue": 6,
        "violet": 7,
        "grey": 8,
        "white": 9
    }

    result = (color_codes[colors[0]] * 10 + color_codes[colors[1]]) * (10 ** color_codes[colors[2]])

    if result >= 1_000_000_000:
        return f"{result // 1_000_000_000} gigaohms"
    elif result >= 1_000_000:
        return f"{result // 1_000_000} megaohms"
    elif result >= 1_000:
        return f"{result // 1_000} kiloohms"
    else:
        return f"{result} ohms"
