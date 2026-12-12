# if = Do some code only If some conditions are True.
#      Else Do something else.

age = int(input("Enter your age please: "))

if age > 18 :
    print("You are able to Drive.")
elif age < 18:
    print("You are not able to Dive.")


responce = str(input("Do you want Food(Y/N)?: "))

if responce == "Y" :
    print("What you want sir?")
elif responce == "N" :
    print("Sorry! How can , We are Help to you? ")
else:
    print("Sorry!")

is_item =True

if is_item:
    print("This item is Avliable.")
else:
    print("This item is not Avliable.")

