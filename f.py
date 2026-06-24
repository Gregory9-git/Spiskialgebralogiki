#алгебра-логики
a = int(input())
b = int(input())
c = int(input())
if a == b == c:
    print("3")
elif a == b != c or a == c != b or b == c != a:
    print("2")
else:
    print("0")
a = [1,13,223,22,232,"Hello"]
print(a[int(input())])
a.append(100)
t ="Privet"
print(t[0])
print(len(t))
o = [14, 5]
b =[12, 4]
print(o+b)
print(o*3)
faworite = ["пицца","суп с чечевицей","морковка по корейски","макороны с сыром"]
faworitd = ["читать книги","играть в компьютерные игры","гулять","фотографировать растения"]
print(faworite + faworitd)
pokupki = ["морковь","салат","масло сливочное",""]
print(pokupki)
pokupki.append(input())
print(pokupki)
print(pokupki[4])
f = [int(input()), int(input()), int(input())]
if f[0]>f[1]>f[2]:
    print("В порядке убывания")
else:
    print("В порядке неубывания")