product1 = float(input("Enter the price of first product : $"))
product2 = float(input("Enter the price of second product : $"))
product3 = float(input("Enter the price of third product : $"))

avg = product1 + product2 + product3
print(f'Total : ${product1 + product2 + product3}')
print(f'Avrage : ${round(avg/3 , 2)}')
print(f'Maximum ${max(product1, product2, product3)}')
print(f'Minimum ${min(product1, product2, product3)}')




