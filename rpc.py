import random               #import random module
won=0                       #setting values of winning or losing to zero to reset the score on the closure of the program                     
lost=0
user_score=0
bot_score=0
possibility= ['rock','paper', 'scissor']           #using a list where rock=0, paper=1, scissor=2

#Get Input
while True:
    user_input= input('Type Rock, Paper, Scissor : ').lower()                 #.lower() converts all inputs to lowercase
    if user_input not in possibility:
         continue          #checks if input given is rock, paper or scissor if not, it loops the while true statement
    break   

#Get Random no. from 0-2      
rand = random.randint(0,2)
c_choice=possibility[rand]    #this makes the computer pick a random no. from range specified 0-2 as done on line before and returns a value 
print('Computer picked', c_choice)

#main
while True:
    if user_input=='rock' and c_choice=='scissor':
            print('You won!')
            user_score+=1
    else:
         print('You lost...')
         bot_score+=1
    if user_input=='rock':
         break

    if user_input=='scissor' and c_choice=='paper':
        print('You won!')
        user_score+=1
    else:
         print('You lost...')
         bot_score+=1
    if user_input=='scissor': 
         break
    
    if user_input=='paper' and c_choice=='rock':
        print('You won!')
        user_score+=1
    else:
         print('You lost...')
         bot_score+=1
    if user_input=='paper':
         break
    
    if user_input==c_choice:
        print('Its a draw...')
        continue
    break

print("Your score is",user_score,"and Computer's score is",bot_score)

if bot_score==0:
    print("A flawless victory, the bot didn't even stand a chance")

print('Thank you for playing')
