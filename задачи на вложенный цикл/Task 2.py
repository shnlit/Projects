number = int(input('Введите число: '))
number_1 = number
last_digit = number_1 % 10
number_2 = 0
number_3 = 0

while number_1 > 0:
    last_digit = number_1 % 10
    number_2 = number_2 + last_digit
    number_1 //= 10

while number_2 > 0:
    last_digit = number_2 % 10
    number_3 = number_3 + last_digit
    number_2 //= 10
print(f'Цифровой корень {number}: {number_3}')
