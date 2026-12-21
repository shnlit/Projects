numbers = [10, 20, 30, 40, 50]

int_num = int(input('Введите число: '))

for i in range (len(numbers)):
    if int_num == numbers[i]:
        print(f'Индекс введенного вами числа - {i}')
        exit()
print('Нет такого числа')
