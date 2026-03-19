import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '0', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*']

print("Welcome to the password generator!")
nr_l=int(input("how many letters would you like in your password?\n"))
nr_s=int(input("how many symbols would you like?\n"))
nr_n=int(input("how many numbers would you like?\n"))

#hard
pwd_list = []

for char in range(0, nr_l):
    pwd_list.append(random.choice(letters))

for char in range(0, nr_s):
    pwd_list.append(random.choice(symbols))

for char in range(0, nr_n):
    pwd_list.append(random.choice(numbers))

print(pwd_list)
random.shuffle(pwd_list)
print(pwd_list)

pwd=""
for char in pwd_list:
    pwd+=char

print(f"\n Your Password is: {pwd}")

#easy
pwd = ""

for char in range(0, nr_l):
    pwd.append=random.choice(letters)

for char in range(0, nr_s):
    pwd.append=random.choice(symbols)

for char in range(0, nr_n):
    pwd.append=random.choice(numbers)

print(pwd)
