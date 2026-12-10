from geom_v2 import distance

x1 = float(input('Enter x1: '))
y1 = float(input('Enter y1: '))
x2 = float(input('Enter x2: '))
y2 = float(input('Enter y2: '))

d = distance((x1, y1), (x2, y2))
print(f'[v2] The distance between ({x1}, {y1}) and ({x2}, {y2}) is {d}')