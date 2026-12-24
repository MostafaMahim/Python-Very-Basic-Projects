import random

three_options = ["Rock","Paper","Scissors"]
computer_point = 0
user_point = 0

while True:
    print("""
          1. Rock
          2. Paper
          3. Scissors
          """)
    #computer will generate computer's option
    computer_input = random.choice(three_options)
    
    #asking user what option you would like to choose
    user_input = input("Choose 1, 2 or 3:   ").strip()
    
    if user_input == "1":
        user_input = "Rock"
        if computer_input == "Rock":
            print("game tie")
        elif computer_input == "Scissors":
            user_point += 1
            print('User Win...')
            
        else:
            computer_point += 1
            print('Computer Win...')
        
    elif user_input == "2":
        user_input = "Paper"
        if computer_input == "Rock":
            user_point += 1
            print("User Win...")
        elif computer_input == "Scissors":
            computer_point += 1
            print("Computer Win...")
        else:
            print('game tie')
        
    elif user_input == "3":
        user_input = "Scissors"
        if computer_input == "Paper":
            user_point += 1
            print("User Win...")
        elif computer_input == "Rock":
            computer_point += 1
            print("Computer Win...")
        else:
            print('game tie')
    else:
        print('Please choose between 1-3')
        continue
     
    if user_point == 5:
        print("User Win...Congratulation.Thank you")
        break
    if computer_point == 5:
        print("Um sorry. Computer WIn. Try Again.")
        break
   
            

print(f'Computer Point: {computer_point}')  
print(f'User Point: {user_point}')  
    
