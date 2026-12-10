from geom_v3 import Point, distance

x1 = float(input('Enter x1: '))
y1 = float(input('Enter y1: '))
x2 = float(input('Enter x2: '))
y2 = float(input('Enter y2: '))

pt1 = Point(x1, y1)
pt2 = Point(x2, y2)

print(f'pt1 is {pt1}, and pt2 is {pt2}')
print('----------')
print(pt2)
print('----------')


d = distance(pt1, pt2)
print(f'[v3] The distance between ({x1}, {y1}) and ({x2}, {y2}) is {d}')