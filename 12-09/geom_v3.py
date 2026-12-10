from math import sqrt

class Point:
    """ Represents a mathematical point in the
        two-dimensional Cartesian coordinate plane. """
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __repr__(self) -> str:
        return f'<{self.x}, {self.y}>'


def distance(p1: Point, p2: Point) -> float:
    """ Computes the distance between the points p1 and p2. """
    return sqrt((p2.x - p1.x)**2 + (p2.y - p1.y)**2)