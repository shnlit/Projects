prices_str = '100 50 200 150 75 300'
prices_num = [int(x) for x in prices_str.split()]

print(prices_str.split())
print(prices_num)

prices_num.remove(max(prices_num))
print(prices_num)

prices_num.append(int(0.5 * max(prices_num)))
print(prices_num)

prices_num.sort()
print(prices_num)

print(*prices_num, sep = ', ')

print(sum(prices_num)/len(prices_num))
