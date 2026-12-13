#  Python Distance Converter .

length = float(input("Enter Distance in kilometer(Kg):"))
unit = input("Chose Unit[Meter(m), Mentimeter(cm), Miles(M)]: ")

if unit == "m":
    length = length * 1000
    print(f'Meter: {length}')
elif unit == "cm":
    length = length * 100000
    print(f'Centimeter: {length}')
elif unit == "M":
    length = length * 0.621371
    print(f'Miles: {length}')
else:
    print(f'This {unit} unit is not Valid here.')

