import random


secret = random.randint(1,10)
counts = 0
while True:
 try:
    guess  = input("Guess a random number between  1-10...   ")
    if guess == "":
        print("Can not be empty...Sorry")
        continue
        
    guess = int(guess)
    if guess in range(1,11):        
      counts += 1

      if guess > secret:
            print('Too High!')
      elif guess < secret:
            print('Too Low!')
      else:
        print("You are correct!") 
        print(f"Your attempts: {counts}. Thank you")
        break
    else:
        print("Choose between 1 to 10.Thank you")


#if client type something without number
 except ValueError:
    print("Must be a number ")
    

