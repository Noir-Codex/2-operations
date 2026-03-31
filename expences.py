food = int(input("Сколько вы тратите на еду?: "))
transport = int(input("Сколько вы тратите на транспорт?:"))
entertainments = int(input("Сколько вы тратите на развлечения?:"))

total_amount = food + transport + entertainments
average = total_amount / 3

print("Вы потратили", total_amount, "рублей")
print("Среднее", average, "рублей")