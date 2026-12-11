from math import sqrt, pi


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


class Circle:
    """ Represents a circle object defined by its center location
        and radius. """
    def __init__(self, center: Point, radius: float) -> None:
        self.center = center
        self.radius = radius

    def __repr__(self) -> str:
        return f'<< Circle centered at ({self.center.x}, {self.center.y}) with radius {self.radius} >>'

    def area(self) -> float:
        """ Returns the area of the circle object. """
        return pi * self.radius**2

    def circumference(self) -> float:
        """ Returns the circumference of the circle object. """
        return 2 * pi * self.radius

    def expand(self, amt: float) -> None:
        """ Increases the radius of a circle by the given amount. 
            A negative amt decreases the circle's radius but
            does not shrink it below zero. """
        if self.radius + amt >= 0:
            self.radius += amt

    def move(self, pt: Point) -> None:
        """ Relocates a circle's center to the coordinates of the 
            given point. """
        self.center.x = pt.x 
        self.center.y = pt.y 

    def intersect(self, other: Circle) -> bool:
        """ Returns True if the other circle object
            overlaps this circle object (self); otherwise,
            returns false. """
        # Compute the distance between the two centers
        return distance(self.center, other.center) < self.radius + other.radius