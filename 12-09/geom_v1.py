from math import sqrt

def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """ Computes the distance between the points (x1, y1) and (x2, y2). """
    return sqrt((x2 - x1)**2 + (y2 - y1)**2)