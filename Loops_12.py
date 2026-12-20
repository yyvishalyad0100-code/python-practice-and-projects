#while loop = perform some code WHILE some condition remains true

name = input("Enter Your Name: ")

while name == "":
    print("You Did't enter your name.")
    name = input("Enter Your Name: ")
print(f'Hello {name}')

age = int(input("Enter Your Age: "))

while age < 0 :
    print("Age can't be negative")
    age = int(input("Enter Your Age: ")) # when we take age possitive we are come outside the loop
print(f'You are {age} Years old.')

food = input("Enter food name (Q / Quite)")

while not food == "Q":
    print(f'You Like {food}')
    food = input("Enter food name (Q / Quite)")
print("bye")

num = int(input("Enter a # between 1 - 10: "))

while num < 1 or num > 10:
    print(f"{num} is not valid")
    num = int(input("Enter a # between 1 - 10: "))

print(f"You picked the number {num}")
