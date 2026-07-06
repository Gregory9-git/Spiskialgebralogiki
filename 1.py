a = int(input("1-бумага,2-ножницы,3-камень "))
import random
b = random.randint(1,3)
print("Вы:",a, "Компьютер:", b)
if b == 1 and a == 3 or b == 2 and a == 1 or b == 3 and a == 2:
    print("Компьютер победил!")
elif b == 3 and a == 1 or b == 1 and a == 2 or b == 2 and a == 3:
    print("Вы победили!")
else:
    print("Ничья")
#var =["бумага","ножницы","камень"]
#s = input()
#comp = random.choice{var}
#if comp = s
#elif comp =="ножницы"
#    if =="бумага"
#       print("Проигрыш")
#    elif =="камень"
#       print("победа")
#elif comp =="ножницы"
#    if =="бумага"
#       print("Проигрыш")
#    elif =="камень"
#elif comp =="ножницы"
#    if =="бумага"
#       print("Проигрыш")
#    elif =="камень"
