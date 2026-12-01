#1
san = 1
while san <= 10:
    print(san)
    san += 1
#2

son = 1

while san <= 20:
    if san % 2 == 0:
        print(san)
    san += 1
#3

son = 1

while san <= 5:
    print(son, " kvadrati:", san ** 2)
    san += 1
#4

number = 10

while number >= 1:
    print(number)
    number -= 1
#5

while True:
    san = int(input("San kirit: "))

    if san > 0:
        print("Musbat son")
    elif san < 0:
        print("Manfiy son")
    else:
        print("Dastur tawsildi!")
        break
#6

names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]

for name in names:
    if name == "Sardor":
        break
    print(name)
#7

numbers = [5, -3, 8, -1, 10, 4]

for san in numbers:
    if san < 0:
        continue
    print(san)

#8

numbers = [10, 20, 30, 50, 40, 15]

summa = 0

for san in numbers:
    summa += san
    print(summa)

    if summa > 100:
        print("jami 100 den asti!")
        break
#9

while True:
    print("1. Salem")
    print("2. shigiw")

    tanlaw = input("Tanla: ")

    if tanlaw == "1":
        print("Salem!")

    elif tanlaw == "2":
        print("Dastur tawsildi!")
        break
#10

sanlar = [10, -5, 20, 0, 30, -8, 40]

for san in sonlar:
    if son < 0:
        continue

    if san == 0:
        break

    print(san)























