# Logical Oprators = Used on Conditional Statement.

#              and = checks two or more conditions are True
#               or = checks if at least one condition is True
#              not = True if condition is False, and vice versa

tem = 45

if tem > 0 and tem < 30:  #There we need to correct both statements tem>0 as well as tem<30.
    print("Temprature is Good.")
else :
    print("Temprature is Bad.")

if tem < 0 or tem > 30: # There we need to only correct on statemen ya toh tem > 30 ya tem < 0 agar ek statement true hai toh pure if stement true ho jayege.
    print("Temprature is Bad.")
else:
    print("Temprature is Good.")


sunny = True

if not sunny:
    print("It is sunny today.")
else:
    print("It is cloody today.")
