count = 0

while True:
    name = input('Введите имя: ')
    if name == 'Александра':
        while True:
            name = input('Введите имя: ')
            if name == 'Левон':
                print(count)
                exit()
            count += 1
