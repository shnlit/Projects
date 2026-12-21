prices = [1500, 500, 2000, 3500, 1000, 4500]

print('Самая дорогая цена -', max(prices))
print('Самая дешевая цена -', min(prices))
print('Общая стоимость всех товаров -', sum(prices))
print(f'Средняя цена товара - {sum(prices) / len(prices):.2f}')
