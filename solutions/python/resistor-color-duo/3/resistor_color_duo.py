"""Functions for calculating resistor values from color band codes."""
def value(colors):
    """Return the resistance value of a resistor based on its two color bands."""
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

    return (color_codes[colors[0]]*10) + color_codes[colors[1]]
        