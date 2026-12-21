word = input('Введите слово: ')

word = list(word.lower())
word_2 = word[::-1]

if word == word_2:
    print('Это палиндром')
else:
    print('Это не палиндром')
