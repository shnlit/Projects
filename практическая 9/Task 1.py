end_num = int(input('Введите число: '))
num = 0

while num < end_num:
    num += 1
    if (5 <= num <= 9) or (17 <= num <= 37) or (78 <= num <= 87):
        continue
    print(num)
