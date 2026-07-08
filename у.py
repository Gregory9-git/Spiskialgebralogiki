alphabet = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"
text = input("Введите текст").upper()
key = input("").upper()
sh = ""
for i in range(len(text)):
    t = alphabet.index(text[i])
    k = alphabet.index(key[i%len(key)])
    sh +=alphabet[(k+t)%len(alphabet)]
print(sh)
