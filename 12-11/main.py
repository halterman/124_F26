from geom import Point, Circle

if __name__ == "__main__":
    circ1 = Circle(Point(4.5, 2), 5)
    print('circ1:', circ1)
    circ1.expand(7)
    print('(Expand circ1 by 7)')
    print('circ1:', circ1)

    circ1.expand(-3)
    print('(Expand circ1 by -3)')
    print('circ1:', circ1)

    circ1.expand(-20)
    print('(Expand circ1 by -20)')
    print('circ1:', circ1)
    
    circ1.move(Point(0, 0))
    print('(Move circ1 to (0, 0))')
    print('circ1:', circ1)

    circ2 = Circle(Point(1, 1), 3)
    print('circ2:', circ2)
    print('Circles circ1 and circ2 overlap?', circ1.intersect(circ2))

    circ3 = Circle(Point(20, 1), 10)
    print('circ3:', circ3)
    print('Circles circ1 and circ3 overlap?', circ1.intersect(circ3))
