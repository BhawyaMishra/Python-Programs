print("Welcome to Python Pizza!")
size=input("What size of Pizza would you like? S M L: ")
pepperoni=input("Would you like pepperoni on your pizza? Y or N: ")
extra_cheese=input("Would you like extra cheese on your pizza? Y or N: ")
bill=0
if size=="S":
    bill+=15
elif size=="M":
    bill+=20
else:
    bill+=25

if pepperoni=="Y":
    if size=="S":
        bill+=2
    else:
        bill+=3

if extra_cheese=="Y":
    bill+=1

print(f"Your final bill is:${bill}")
