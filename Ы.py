a = int(input())
if a%2 == 0:
    print("Число чётное")
else:
    print("Число не чётное")
#20562056205620562056205620562056
b = 360/a
s = float(input())
import random
import turtle as t
t.colormode(255)
t.speed(0)
t.color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
d = 0
while True:
  while(d < a):
    t.left(b)
    t.forward(50)
    d = d+1
  d =0
  t.left(s)
  t.color(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))