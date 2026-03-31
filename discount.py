price = int(input("Цена товара?: "))
discount = int(input("Какой процент скидки?: "))

result = price * discount / 100
discounted_price = price - result

print("Итоговая стоимость с учетом скидки", discounted_price, "рублей")