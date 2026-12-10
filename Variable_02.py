# Variable = It is a container who contains value like(sting, integer, float and boolean).
           # A variable behaves as if it was the value  contains. 
           # The terms in brackets known as Data Types.

# Strings
first_name = "Bro"  # This is a string datatype variable.
favourite_food = "Pizza"
Email = "pyhton@0100.com"

print(f'Hello {first_name}.') # There is f-string in bracket .
A = f'You like {favourite_food}.' # A Variable of a f-string.
print(A)
print(f'Your Email {Email}')

# Integers
age = 16   # This is a integer dataype variable.
quantity = 3
num_of_students = 30

print(f'You are {age} year old.')
print(f'You are buy {quantity} items.')
print(f"Your class has {num_of_students} students.")

# Floats
price = 10.99  # This is a float datatype variable.
gpa = 9.5  
distance = 5.5   

print(f'The Price is ${price}')
print(f'Your G.P.A. is: {gpa}')
print(f'You ran {distance}km')

#Boolean
is_student = True # This is a boolean datatype variable.

print(f'Are you a student:? {is_student}')

if is_student:
    print("You are a student.")
else:
    print("You are not a student.")

for_sell = False

if for_sell:
    print("This item is for sell.")
else:
    print("This item is not avaliable.")








