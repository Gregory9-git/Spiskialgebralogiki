#циклы
i = 0
x = [1,2,3,4,5,6]
while(i < len(x)):
    print(x[i])
    i = i+1
print("Введите положительное число, пожалуйста.")
a = int(input())
while a == 0 or a < 0:
    print("Введите положительное число, пожалуйста.")
    a = int(input())