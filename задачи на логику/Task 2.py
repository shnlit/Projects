num_1 = int(input('Введите 1-ое число: '))
num_2 = int(input('Введите 2-ое число: '))
sum_even = 0
sum_odd = 0

for i in range(min(num_1, num_2), max(num_1, num_2) + 1):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odd += i

print(f'Разность {sum_even} - {sum_odd} = {sum_even - sum_odd}')