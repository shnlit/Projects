number = int(input('Введите натуральное число: '))
last_digit = number % 10

count_3 = 0
count_last = 0
count_even = 0
sum_bigger_5 = 0
prod_bigger_7 = 1
count_0_and_5 = 0

while number > 0:
    digit = number % 10
    if digit == 3:
        count_3 += 1
    if digit == last_digit:
        count_last += 1
    if digit % 2 == 0:
        count_even += 1
    if digit > 5:
        sum_bigger_5 += digit
    if digit > 7:
        prod_bigger_7 *= digit
    if digit == 0 or digit == 5:
        count_0_and_5 += 1
    number //= 10

print(
    f'Количество цифр 3: {count_3}',
    f'Сколько раз встречается последняя цифра ({last_digit}): {count_last}',
    f'Количество чётных цифр: {count_even}',
    f'Сумма цифр, больших пяти: {sum_bigger_5}',
    f'Произведение цифр, больших семи: {prod_bigger_7}',
    f'Сколько раз встречаются цифры 0 и 5: {count_0_and_5}',
    sep = '\n'
)
