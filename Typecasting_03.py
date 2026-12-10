# Typecasting = The process to converting a value of one Data Type into another
            # (string, integer, float, boolean)
            # Explicit vs Implicit.

# Explicit.
# way to print type value.
name = "bro"
age = 16
gpa = 9.1
student = True

print(type(name))
print(type(age))
print(type(gpa))
print(type(student))

# integer to float.
product_name = "NexaFlow"
quantity = 98
price = 10.99
online = True

quantity = float(quantity)
print(quantity)
print(type(quantity))

# Float to Integer.
Animal_name = "Tiger"
weight = 80
speed = 112.54
It_fast = True

speed = int(speed)
print(speed)
print(type(speed))

# boolean to string.
car_name = "swift"
average = 45 
It_price = 1000.999
for_sell = False

for_sell = str(for_sell)
print(for_sell)
print(type(for_sell))


# to boolean.
string_val = "Hello, Python."
integer_val = 18
float_val = 34.675
boolean_val = False

integer_val = bool(integer_val)
print(integer_val)
print(type(integer_val))

string_val = bool(string_val)
print(string_val)
print(type(string_val))
# There are some importent cases for empity string variable or int value variable containg zero value output is False.



# implicit.(This type Of Typecasting happened automitically)
x = 2
y = 2.0
x = x / y
y = x + y
print(x)



