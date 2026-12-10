count = 0

while True:
    grade = int(input('Введите число: '))
    if grade <= 0 or grade > 5:
        break
    elif grade == 5:
        count += 1

print(f'Кол-во пятерок - {count}')