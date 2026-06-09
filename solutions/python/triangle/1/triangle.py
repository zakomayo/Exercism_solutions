def equilateral(sides):
    while 0 not in sides:
        return sides[0] == sides[1]  == sides[2]
    return False
        
def isosceles(sides):
    sides = sorted(sides)
    while 0 not in sides and ((sides[0] + sides[1])> sides[2]):
        return (sides[0] == sides[1]) or (sides[0] == sides[2]) or (sides[2] == sides[1])
    return False


def scalene(sides):
    sides = sorted(sides)
    while 0 not in sides and ((sides[0] + sides[1])> sides[2]):
        return sides[0] != sides[1] != sides[2]
    return False
