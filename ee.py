text = input("Введите текст")
key =int( input("Введите ключ"))
rez =""
for char in text:
    rez += chr(ord(char)+key)

print(rez)