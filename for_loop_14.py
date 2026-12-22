#2. For loop
# Repeat something a fixed number of times.
# Example: Print Hello 5 times.

for x in range(1 , 11):
    print(x)
print("HAPPY NEW YEAR")
for counter in range(2 , 11 , 2):
    print(counter)
print("THIS YEAR IS GOING GOOD")
for x in reversed(range(1 , 11)):
    print(x)


name = "vishal yadav"

for i in name:
    print(i)

for x in range(1 , 21):
    if x == 13:
        continue
    else:
        print(x)

for x in range(1 , 21):
    if x == 13:
        break
    else:
        print(x)