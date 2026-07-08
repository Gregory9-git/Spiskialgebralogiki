import math
a = float(input())
b = float(input())
S = (a*b)/2
a2 = a*a
b2 = b*b
print("Площадь:", S)
c = math.sqrt(a2+b2)
L = a+b+c
print("Периметр:",L)