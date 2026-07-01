l = input()
days = 31
if l == "апрлель" or l == "июль" or l == "сентябрь" or l == "ноябрь":
    days = 30
elif l ==  "февраль":
    days ="28 или 29"
else:
    print(30)
print("В месяце " +  l + " дней " + str(days))