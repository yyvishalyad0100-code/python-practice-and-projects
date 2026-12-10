import math
# hypotenuse = int(input("Enter The Hypotenuse of Rightangle = "))
heigth = float(input("Enter The Heigth of Rightangle = "))
base = float(input("Enter Base of Rightangle = "))

sequre_hypotenuse = pow(heigth , 2) + pow(base , 2)

hypotenuse = math.sqrt(sequre_hypotenuse)

print(f'The Hypotenuse of Rightangle = {round(hypotenuse , 0)}m')


