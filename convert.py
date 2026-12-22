#convert python

weight = float(input("Enter your weight: "))
unit = input("Enter the unit Kg or Lb? ")

if unit == "kg":
    weight = weight * 2.205
    unit = "lb"
elif unit == "lb":
    weight = weight / 2.205
    unit = "kg"
else:
    print(f"{unit} is an invalid unit")

print(f"Your weight is {round(weight, 1)} {unit}")



