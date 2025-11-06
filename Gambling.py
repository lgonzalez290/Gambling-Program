## Defining all of the varibales

import random, os, math, time
money = 100 
Broke = True 
playingS = True 
playing = True
playingB = True
playAS = None 
playerH = 0
dealerH = 0
dealer17 = False
gamend = False 
moneyM = money - 100
hearts =  ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
diamonds = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
clubs = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
spades = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
cards = [hearts,spades,clubs,diamonds]
suits = ["hearts, clubs, spades, diamonds "]
deck = []
players = []
girlNR = 0
boyNR = 0
aceEP = None
aceED = None
blackjackP = 0
def clear_screen():
    """Clears the terminal screen based on the operating system."""
    # For Windows
    if os.name == 'nt':
        _ = os.system('cls')
    # For macOS and Linux
    else:
        _ = os.system('clear')

print("Welcome to Lucas 's Casionos")
name = input("What is your name :")

## This makes sure ethier player doesnt bet too munch and asks for name

while Broke :
    print("Wallet: " + str(money) + " dollars")
    gAmount= int(input("How much money would you like to gamble today !!!!!! :"))
    if gAmount > money:
        print("Sorry you cant do that")
        continue
    else:
        Broke = False 
    

##  Decding games 
    print(" ")
    while playing :
        game = input("What game would you like to play today ? (S)lots (B)lackjack (P)oker (C)hange bet (Q)uit :")
        ## Slots loop
        if game == "S":                                                                     
            playingS = True
            time.sleep(3)
            clear_screen()
            print("Slots I see your a real gambling man.")
            print(" ")
            print("All right welcome to slots you know to play you will press enter and spin")
            print(" ")
            print("If the four numbers you spin are the same then you win the money you betted")
            
            while playingS:    
                sNum1 = random.randint(1,5)
                sNum2 = random.randint(1,5)
                sNum3 = random.randint(1,5)
                sNum4 = random.randint(1,5)
                time.sleep(5)
                clear_screen()
                spin=input("Spin...")
                print("Here we go")
                print(sNum1,sNum2,sNum3,sNum4)

                if sNum1 == sNum2 == sNum3 == sNum4:
                    print("Jackpot!!!!!!!")
                    money = (gAmount*5)+money
                    print("Wallet : "+str(money)+" dollars")


                else:
                    money=money-gAmount
                    print("Better luck next time loser you lost "+str(gAmount)+" dollars")
                    print("Wallet : "+str(money)+" dollars")
                    
                if money <= 0:
                    print("Lock in twwin get your money up not your funny up")
                    playing = False
                    playingS = False
                    break 
                
                again = input("Do you want to play again Y/N :")
                if again == "N":
                    break
                
                if again == "Y":
                    continue
                
        elif game == "B":
            print("Welcome to blackjack in blackjack the goal is to reach 21")
            print(" ")
            print("You and the dealer will be dealt cards and your goal is for your cards to add up to equal 21 but not go over 21")
            print(" ")
            start=input("Would you like to start the game Y/N :")
            time.sleep(3)
            clear_screen()
            
            if start == "Y":
                startHplayer = random.randint(1,10)
                startHdealer = random.randint(1,10)
                
                if startHdealer == 1:
                    startHdealer = 11
                elif startHplayer == 1:
                    startHplayer = 11 

                playerH += startHplayer
                dealerH += startHdealer

                print("You have " + str(playerH))
                print("The dealer has " +str(dealerH))
            
            while playingB:
                dealerN = random.randint(1,10)
                playerN = random.randint(1,10)
                
                    
                hitONah = input("Do you wanna hit : Y/N :")
                time.sleep(3)
                clear_screen()
                
                if dealerH >= 17: 
                    dealer17 = True
                
                if hitONah == "Y":
                    if dealer17 == False:
                        dealerH += dealerN
                    
                    playerH += playerN
                    print("Your hand "+ str(playerH))
                    print("Dealer's hand "+ str(dealerH))
                    
                

                elif hitONah == "N":
                    if dealer17 == False:
                        dealerH += dealerN
                    print("The dealer hits his hand is "+ str(dealerH))
                    print("Your hand is "+ str(playerH))
                
                    if playerH == dealerH:
                        print("Draw")
                        continue
                    
                    elif playerH > dealerH:
                        print("You win Yippe you won "+str((gAmount))+" dollars")
                        money+=gAmount
                        print("Wallet "+str((money))+" dollars")
                        gamend = True
                    
                    elif dealerH < playerH :
                        print("You lost and your a loser "+str((gAmount)))
                        money-= gAmount
                        print("Wallet "+str((money))+" dollars")
                        gamend = True 
                    

                if playerH > 21:
                    print("You busted sorry you lost "+str(gAmount))
                    money-=gAmount
                    print("Wallet "+str(money)+" dollars")
                    gamend = True
                     
                
                elif dealerH > 21:
                    print("The dealer busted you win "+str(gAmount))
                    money+=gAmount
                    print("Wallet "+str(money)+" dollars")
                    gamend = True
                      
                
                elif playerH == 21:
                    print("You win "+str(gAmount))
                    money+=gAmount
                    print("Wallet "+str(money)+" dollars") 
                    gamend = True 
                     


                elif dealerH == 21: 
                    print("You lose"+str(gAmount)+ "loser")
                    money-= gAmount
                    print("Wallet " + str(money)+" dollars")
                    gamend = True
                     
                
                
                if gamend == True:
                    time.sleep(3)
                    clear_screen()
                    playagainb = input("Do you want to play again Y/N : ")
                    if playagainb == "Y":
                        dealerH = 0
                        playerH = 0
                        dealer17 = False
                        gamend = False 
                        continue

                    
                    elif playagainb == "N":
                        gamend = False
                        break 
                    
                    if money == 0:
                        break
                        
                        
        elif game == "P":
            print("Sorry out of service at the moment")
        

            print("Welcome to poker if you don't know the agme I don't know what to tell you")
            playerAmount = int(input("How many players do you want ot play with? :"))

        
        if game == "C":
            new_bet = int(input("Enter your new bet amount: "))
            if new_bet > money:
                print("You can't bet more than you have!")
            elif new_bet <= 0:
                print("Bet must be more than 0 dollars !")
            else:
                gAmount = new_bet
                print("Your new bet is "+str(gAmount)+" dollars")
                continue
    
        elif game == "Q":
            print(" ")
            print("Thank you for playing at Lucas Casiono ")
            print(" ")
            print("You left with "+str(money)+" dollars")
            
            if moneyM > 0:
                print(" ")
                print("You made "+str(moneyM))
                break
            
            elif moneyM < 0:
                print(" ")
                print("You lost"+ str(abs(moneyM))+"money loser")
                break
            
            elif moneyM == 0:
                print(" ")
                print("You didn't make nothing go again and make some money.")
                break