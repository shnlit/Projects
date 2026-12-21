numbers = [10, 20, 30, 40, 50]

int_num = int(input('Введи число: '))

for i in range (len(numbers)):
    if int_num == numbers[i]:
        print(i)
        exit()
print('Нет такого числа')
