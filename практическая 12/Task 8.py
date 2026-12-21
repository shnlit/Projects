import random

listok = [random.randint(1, 100) for _ in range(5)]

min_index = listok.index(min(listok))
print(f'Изначальный список - {listok}')
listok[0], listok[min_index] = listok[min_index], listok[0]
print(f'Изменненый список - {listok}')
