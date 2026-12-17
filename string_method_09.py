# name = input("Enter your Full name :")
phone_number = input("Enter you phone num #: ")
# result = len(name) # 8
# result = name.find(" ") # 3
# result = name.rfind("o") # 5
# result = name.capitalize() # only captilize first letter.
# result = name.upper()
# result = name.lower()
# result = name.isdigit() 
# result = name.isalpha()
# result = name.count("a")
result = phone_number.replace("-" , "%")
print(result)

print(help(str))
