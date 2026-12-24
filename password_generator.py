import random
import string

characters = string.ascii_letters + string.digits + string.punctuation
password = ""


print("Note: Length should be between 5 to 8")

# Part 1: keep asking until the length is good
while True:
    try:
        pass_len = int(input("Password Length: "))
        if pass_len >= 5 and pass_len <= 8:
            break
        elif pass_len >= 50:
            print('OH MY GOD ! why too long . ha ha ha')
        else:
            print("minimum length should be 5 to 8.")
    except ValueError:
        print("Input should be a number please.")

# Part 2: make the password
for i in range(pass_len):
    password += random.choice(characters)

print("Your password:", password)

while True:
    password = ''
    another_question = input("Make another? (y/n)").strip().lower()
    if another_question == "y":
        for i in range(pass_len):
            password += random.choice(characters)
        print(f"Your another password is: {password}")
    else:
        print("Thank you ..See you later")
        break
    
