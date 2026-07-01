a = int(input())
b = int(input())
c = int(input())
if a+b > c and a+c > b and b+c > a:
  if a  == c == b:
      print("Равносторонний")
  elif a == c or b == c or a == b:
      print("Равнобедренный")
  else:
      print("Разносторонний")
else:
    print("Такого треугольника не существует")