vehicle = input("Enter vehicle type (two/four/heavy): ").lower()
number = input("Enter vehicle number: ")
hours = float(input("Enter parking hours: "))
if vehicle == "two":
 rate = 20
elif vehicle == "four":
 rate = 50
elif vehicle == "heavy":
 rate = 100
else:
 rate = 0
if rate == 0 or hours <= 0:
 print("Invalid input")
else:
 fee = rate * hours
 print("Vehicle type:", vehicle)
 print("Vehicle number:", number)
 print("Parking hours:", hours)
 print("Total parking fee: Rs.", fee)