coins_count = 0
price = int(input('Введите цену за услугу: '))

while price > 0:
    if price >= 25:
        price -= 25
    elif price >= 10:
        price -= 10
    elif price >= 5:
        price -= 5
    else:
        price -= 1
    coins_count += 1

print(f'Минимальное количество чеканных монет: {coins_count}')