print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
bill_tip = tip / 100 * bill + bill
split = (bill_tip / people)
print("Each person should pay a bill of = ")
print(round(split , 2))

