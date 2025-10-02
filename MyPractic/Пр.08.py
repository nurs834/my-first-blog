number = int (input("Введите сколько чисел будет в списке: "))
sp=[]
for i in range (number):
    number = int(input(f"Введи число {i+1}:"))
    sp.append(number)
print(sp)
s = sum(sp)
print("Сумма чисел=", s)
a = sum(number) / len(number)
print(a)












