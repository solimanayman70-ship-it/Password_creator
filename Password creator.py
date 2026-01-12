import random
import string

print("Welcome to the password generator")
nr_letters = int (input("how many letters do you want? "))
numbers = int (input("how many numbers do you want? "))
symbols = int (input("how many symbols do you want? "))

password =[]

for i in range(0, nr_letters):
    password.append(random.choice(string.ascii_letters))

for i in range(0, numbers):
    password.append(random.choice(string.digits))

for i in range(0, symbols):
    password.append(random.choice(string.punctuation))

random.shuffle(password)
final_password = "" .join (password)
print(final_password)




