import random 
playing=True #initialise
number=random.randint(10,20)#selecting a random number
while playing:
    guess=int(input("give your best guess"))#takes guess from user
    if number==guess:
         print("you won the game")
         print("the number was",number)
         break #stops the code entirely
    else:
         print("your guess is wrong try again ")
