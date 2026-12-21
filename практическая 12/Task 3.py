users = ['Admin', 'Guest', 'User', 'Bot']

users[-1] = 'SuperAdmin'
users.append('Newbie')

print(*users, sep = ', ')
