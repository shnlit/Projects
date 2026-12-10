nums = []
num = 0

while num % 7 == 0:
    num = int(input('Введите число: '))
    nums.append(num)

nums.remove(num)
print(*nums)
