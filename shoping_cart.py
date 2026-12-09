item = input("Which item would you like?: ")
price = float(input("What is the Price?: $"))
quantity = int(input("How many would you want?: "))

total = quantity * price
print(f'You have bought {quantity} x {item}/s')
print(f'Your total is : ${round(total , 2)}')
