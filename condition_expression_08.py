# conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                                             Print or assign one of two values based on a condition
#                                             X if condition else Y

num = 5 
print("Possitive" if num > 0 else "Negaive")
result = "Even" if num % 2 == 0 else "Odd"
print(result)

a = 6
b = 7
max_num = a if a > b else b 
min_num = a if a < b else b
print(max_num)
print(min_num)

age = 25
status = "Adult" if age > 18 else "Child"
print(status)

tem = 30 
weather = "Hot" if tem > 25 else "Cold"
print(weather)

user = "Admin" 
access = "Full Access" if user == "Admin" else "Limted Access"
print(access)






