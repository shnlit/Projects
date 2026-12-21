marks = [5, 4, 3, 5, 2, 5, 4, 3, 5, 5]
count_2 = 0
count_5 = 0

for i in range(10):
    if marks[i] == 2:
        count_2 += 1
    elif marks[i] == 5:
        count_5 += 1

print('Кол-во двоек -',count_2)
print('Кол-во пятерок -' ,count_5)
