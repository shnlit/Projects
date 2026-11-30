num = int(input('Введите число: '))

answer = (num - (num // 2 + num // 3 + num // 5)
    + (num // 6 + num // 10 + num // 15)
    - (num // 30))

print(answer)