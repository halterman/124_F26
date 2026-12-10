from math import sqrt

# Point = tuple[float, float]

def distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """ Computes the distance between the points (x1, y1) and (x2, y2). """
    return sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

# def distance(p1: Point, p2: Point) -> float:
#     """ Computes the distance between the points (x1, y1) and (x2, y2). """
#     return sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)