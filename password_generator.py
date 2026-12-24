import random
import string

characters = string.ascii_letters + string.digits + string.punctuation
password = ""

print("Note: Length should be at least 5")

# Part 1: keep asking until the length is good
while True:
    try:
        pass_len = int(input("Password Length: "))
        if pass_len >= 5:
            break
        else:
            print("Too short. Must be at least 5.")
    except ValueError:
        print("Input should be a number please.")

# Part 2: make the password
for i in range(pass_len):
    password += random.choice(characters)

print("Your password:", password)