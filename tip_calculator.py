print("Welcome to the tip calculator!")
bill=float(input("What was the total bill?$"))
tip=int(input("What percentage tip would you like to give? 10 12 15 "))
people=int(input("How many people to split the bill?"))
total_bill= tip/100*bill + bill
bill_per_person=total_bill/people
final_amt=round(bill_per_person)
print(f"each person should pay ${final_amt}")
