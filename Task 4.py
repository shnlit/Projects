while True:
    number = int(input('Введите натуральное число (0 для выхода): '))
    if number == 0:
        break

    num_str = str(number)
    last_digit = num_str[-1]

    count_3 = 0
    count_last = 0
    count_even = 0
    sum_bigger_5 = 0
    prod_bigger_7 = 1
    count_0_and_5 = 0

    for digit in num_str:
        if digit == '3':
            count_3 += 1
        if digit == last_digit:
            count_last += 1
        if int(digit) % 2 == 0:
            count_even += 1
        if int(digit) > 5:
            sum_bigger_5 += int(digit)
        if int(digit) > 7:
            prod_bigger_7 *= int(digit)
        if digit == '0' or digit == '5':
            count_0_and_5 += 1

    print(f'''
    Количество цифр 3 в числе: {count_3}
    Сколько раз встречается последняя цифра ({last_digit}): {count_last}'
    Количество чётных цифр: {count_even}
    Сумма цифр, больших пяти: {sum_bigger_5}
    Произведение цифр, больших семи: {prod_bigger_7}
    Сколько раз в нём встречаются цифры 0 и 5: {count_0_and_5}''')
