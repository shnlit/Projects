num_1 = int(input('Введите 1-ое число: '))
num_2 = int(input('Введите 2-ое число: '))

for num in range(num_1, num_2 + 1):
    if num == 1:
        continue
    count = 0

    for i in range(2, num):
        if num % i == 0:
            count += 1
            break

    if count == 0:
        print(num)
