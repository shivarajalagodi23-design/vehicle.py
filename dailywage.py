name = input("Enter employee name: ")
wage = float(input("Enter daily wage: "))
days = int(input("Enter working days: "))
total = wage * days
print("Employee:", name)
print("Total wages: Rs.", total)

name = input("Enter employee name: ")
wage = float(input("Enter daily wage: "))
days = int(input("Enter working days: "))
total = (wage * days) + 200
print("Employee:", name)
print("Total wages including bonus: Rs.", total)