import pygame
import random
import matplotlib.pyplot as plt
#Deck Setup
deck=[]
blackjack_deck={}
for suit in ['C', 'S', 'H', 'D']:
    for rank in ['A','2','3','4','5','6','7','8','9','10','J','Q','K']:
        deck.append(suit+rank)
        card_name=(f"{suit}{rank}")
        if rank in ['J','Q','K']:
            value = 10
        elif rank == 'A':
            value = 11
        else:
            value = int(rank)
        blackjack_deck[card_name] = value

#Drawing a new card function
def new_card():
    card=random.choice(deck)
    return card

#Function to give the correct totals for the hand,
#including Ace, so it's both an 11 and 1
def hand_value(hand):
    total = 0
    aces = 0
    for card in hand:
        total += blackjack_deck[card]
        if blackjack_deck[card] == 11:
            aces += 1
    while total > 21 and aces > 0:   # turn aces from 11 into 1 if busting
        total -= 10
        aces -= 1
    return total

#Setting up Pygame
pygame.init()
screen = pygame.display.set_mode((1600, 900))
clock = pygame.time.Clock()

#Setting up the background and the back of the card png used for the Dealer
background = pygame.image.load('Casino.png').convert_alpha()
background = pygame.transform.scale(background, (1600, 900))
card_back = pygame.transform.scale(pygame.image.load('backcard.png').convert_alpha(), (127, 180))

#Saving cards after each hit
image_cache = {}
def card_image(card):
    # Load each card picture only the first time it's needed
    if card not in image_cache:
        img = pygame.image.load(card + '.png').convert_alpha()
        image_cache[card] = pygame.transform.scale(img, (127, 180))
    return image_cache[card]


#Buttons
Hit = pygame.Rect(575,725,200,80)
Stand = pygame.Rect(850,725,200,80)
Deal = pygame.Rect(1125, 725, 200, 80)
Split = pygame.Rect(300,625,200,80)
Double = pygame.Rect(300,725,200,80)

#Button Colors
normal_color = (0,0,0)
hover_color = (0,255,0)

#Setting up the Text
#Hit text for button
font = pygame.font.SysFont("arial", 36)
hit_text = font.render("Hit", True, (255, 255, 255))
hit_text_rect = hit_text.get_rect(center=Hit.center)

#Stand text for button
stand_text = font.render("Stand", True, (255, 255, 255))
stand_text_rect = stand_text.get_rect(center=Stand.center)

#Deal text for button
deal_text = font.render("Deal", True, (255, 255, 255))
deal_text_rect = deal_text.get_rect(center=Deal.center)

#Split text for button
split_text = font.render("Split", True, (255, 255, 255))
split_text_rect = split_text.get_rect(center=Split.center)

#Double text for button
double_text = font.render("Double", True, (255, 255, 255))
double_text_rect = double_text.get_rect(center=Double.center)

#Keeping track of scores for pi chart
userwins=0
dealerwins=0
ties = 0
money=200
show_double=True
show_split=False

#Variables for betting and splitting
bet = 0              #the bet on the hand being played right now
bet_input = ""       #the numbers the player has typed so far
bet_error = ""       #message shown if the bet isn't allowed
betting = True       #True while the player is typing their bet
bankrupt = False     #becomes True when the player has no money left
has_split = False    #True once the player has split (only allowed once)
first_hand = []      #the first hand after a split
split_hand = []      #the second hand after a split
first_bet = 0        #bet on the first hand
split_bet = 0        #bet on the second hand
active_hand = 0      #0 means playing the first hand, 1 means the second hand


#Start a new round by dealing two cards to both the user and dealer,
#then reset the round state
def start_round():
    global user_hand, dealer_hand, round_over, message, show_double
    global has_split, first_hand, split_hand, first_bet, split_bet, active_hand
    user_hand = [new_card(), new_card()]
    dealer_hand = [new_card(), new_card()]
    round_over = False
    message = ""
    has_split = False
    first_hand = []
    split_hand = []
    first_bet = 0
    split_bet = 0
    active_hand = 0
#Called when one split hand is finished (stand, bust or double)
#If it was the first hand we move to the second hand, otherwise the round ends
def end_split_hand():
    global user_hand, bet, first_bet, active_hand, show_double, message
    if active_hand == 0:
        first_bet = bet
        user_hand = split_hand
        bet = split_bet
        active_hand = 1
        if money >= bet:
            show_double = True
        else:
            show_double = False
        message = "Playing Hand 2"
    else:
        finish_split_round()
#The dealer plays and both split hands are paid out
def finish_split_round():
    global round_over, message, userwins, dealerwins, ties, money, bankrupt
#The dealer only needs to play if at least one hand didn't bust
    if hand_value(first_hand) <= 21 or hand_value(split_hand) <= 21:
        while hand_value(dealer_hand) < 17:
            dealer_hand.append(new_card())
    dealertotal = hand_value(dealer_hand)

    #Hand 1 (its bet is first_bet)
    total1 = hand_value(first_hand)
    if total1 > 21:
        result1 = "Bust"
        dealerwins += 1
    elif dealertotal > 21:
        result1 = "Win"
        userwins += 1
        money += first_bet * 2
    elif total1 > dealertotal:
        result1 = "Win"
        userwins += 1
        money += first_bet * 2
    elif total1 < dealertotal:
        result1 = "Lose"
        dealerwins += 1
    else:
        result1 = "Tie"
        ties += 1
        money += first_bet

    #Hand 2 (its bet is bet, because it was the last hand played)
    total2 = hand_value(split_hand)
    if total2 > 21:
        result2 = "Bust"
        dealerwins += 1
    elif dealertotal > 21:
        result2 = "Win"
        userwins += 1
        money += bet * 2
    elif total2 > dealertotal:
        result2 = "Win"
        userwins += 1
        money += bet * 2
    elif total2 < dealertotal:
        result2 = "Lose"
        dealerwins += 1
    else:
        result2 = "Tie"
        ties += 1
        money += bet

    message = f"Hand 1: {result1} | Hand 2: {result2} (Dealer {dealertotal})"
    round_over = True
    if money <= 0:
        money_overtime.append(money)
        bankrupt = True

#Check for a natural blackjack (21 on the first two cards) right after the deal
def check_blackjack():
    global round_over, message, userwins, dealerwins, ties, money, bankrupt, show_double
    user_bj = hand_value(user_hand) == 21
    dealer_bj = hand_value(dealer_hand) == 21

    if not user_bj and not dealer_bj:
        return   #nobody has blackjack, play continues normally

    if user_bj and dealer_bj:
        message = "Both have Blackjack. It's a tie"
        ties += 1
        money += bet                     #bet returned
    elif user_bj:
        winnings = (bet * 3) // 2        #3:2 payout
        message = f"Blackjack! You win ${winnings}"
        userwins += 1
        money += bet + winnings          #bet back + winnings
    else:
        message = "Dealer has Blackjack. You lost"
        dealerwins += 1

    round_over = True
    show_double = False
    if money <= 0:
        money_overtime.append(money)
        bankrupt = True


#The cards are dealt after the player enters a bet,
#so at the start the table is empty instead of calling start_round()
#start_round()
user_hand = []
dealer_hand = []
round_over = True
message = ""
money_overtime = [200,]


#Music
pygame.mixer.init()
pygame.mixer.music.load("casinomusic.mp3")
pygame.mixer.music.play(-1)




#Starting the game
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        #Typing a bet. Numbers type, Backspace deletes, Enter confirms
        if event.type == pygame.KEYDOWN and betting:
            if event.key == pygame.K_BACKSPACE:
                bet_input = bet_input[:-1]
                bet_error = ""
            elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                if bet_input != "" and int(bet_input) >= 1 and int(bet_input) <= money:
                    bet = int(bet_input)
                    money -= bet
                    start_round()
                    betting = False
                    bet_error = ""
                    #Can only double if there is enough money for a second bet
                    if money >= bet:
                        show_double = True
                    else:
                        show_double = False
                    check_blackjack()
                else:
                    bet_error = "Bet must be between $1 and $" + str(money)
            elif event.unicode != "" and event.unicode in "0123456789" and len(bet_input) < 7:
                bet_input += event.unicode
                bet_error = ""
                    
#Tracking if the mouse clicks the Hit button, and giving the user another card
        if event.type == pygame.MOUSEBUTTONDOWN:
            if Hit.collidepoint(event.pos) and not round_over:
                user_hand.append(new_card())
                show_double = False
                show_split=False
                if hand_value(user_hand) > 21:
                    if has_split:
                        end_split_hand()
                    else:
                        message = "You busted!"
                        dealerwins += 1
                        round_over = True
                        if money <= 0:
                            money_overtime.append(money)
                            bankrupt = True

            elif Split.collidepoint(event.pos) and show_split and not round_over:
                money -= bet
                split_bet = bet
                has_split = True
                active_hand = 0
                first_hand = user_hand
                second_card = user_hand.pop()
                split_hand = [second_card]
                user_hand.append(new_card())
                split_hand.append(new_card())
                show_split = False
                if money >= bet:
                    show_double = True
                else:
                    show_double = False
                message = "Playing Hand 1"
#Double and Stand while playing split hands
            elif Double.collidepoint(event.pos) and show_double and not round_over and has_split:
                money -= bet
                bet = bet * 2
                user_hand.append(new_card())
                show_double = False
                end_split_hand()
            elif Stand.collidepoint(event.pos) and not round_over and has_split:
                end_split_hand()
                    
#Tracking if the mouse clicks the Double button,
#giving the user a card, and allowing the dealer to play
            elif Double.collidepoint(event.pos) and show_double and not round_over:
                    money -= bet
                    bet = bet*2
                    user_hand.append(new_card())
                    show_double=False
                    while hand_value(dealer_hand) < 17:
                        dealer_hand.append(new_card())

                    usertotal = hand_value(user_hand)
                    dealertotal = hand_value(dealer_hand)

                    #Logic for who wins
                    if usertotal > 21:
                        message = f"You busted with {usertotal}!"
                        dealerwins += 1
                        money_overtime.append(money)
                    elif dealertotal > 21:
                        message = f"Dealer busts with {dealertotal}. You won!!"
                        userwins += 1
                        money += bet * 2
                        money_overtime.append(money)
                    elif usertotal > dealertotal:
                        message = f"You won!! {usertotal} to {dealertotal}"
                        userwins += 1
                        money += bet * 2
                        money_overtime.append(money)
                    elif usertotal < dealertotal:
                        message = f"You lost. {usertotal} to {dealertotal}"
                        dealerwins += 1
                        money_overtime.append(money)
                    else:
                        message = f"It's a tie at {usertotal}"
                        ties += 1
                        money += bet
                        money_overtime.append(money)
                    round_over = True
                    if money <= 0:
                        money_overtime.append(money)
                        bankrupt = True

#Tracking if the mouse clicks the Stand button, and allowing the dealer to play                
            elif Stand.collidepoint(event.pos) and not round_over:
                while hand_value(dealer_hand) < 17:
                    dealer_hand.append(new_card())

                usertotal = hand_value(user_hand)
                dealertotal = hand_value(dealer_hand)

                #Logic for who wins
                if dealertotal > 21:
                    message = f"Dealer busts with {dealertotal}. You won!!"
                    userwins += 1
                    money += bet * 2
                    money_overtime.append(money)
                elif usertotal > dealertotal:
                    message = f"You won!! {usertotal} to {dealertotal}"
                    userwins += 1
                    money += bet * 2
                    money_overtime.append(money)
                elif usertotal < dealertotal:
                    message = f"You lost. {usertotal} to {dealertotal}"
                    dealerwins += 1
                    money_overtime.append(money)
                    
                else:
                    message = f"It's a tie at {usertotal}"
                    ties += 1
                    money += bet
                    money_overtime.append(money)
                round_over = True    
                if money <= 0:
                    money_overtime.append(money)
                    bankrupt = True

    
     #If the deal button is clicked and the round is over, the game restarts
            elif Deal.collidepoint(event.pos) and round_over and not betting:
                betting = True
                bet_input = ""
                bet_error = ""
                message = ""
                show_split=False
    #Decide if the Split button should show.
    #It only shows if the first two cards have the same VALUE (so a King and a 10 work),
    #the player hasn't already split, and there is enough money for a second bet.
    show_split = False
    if betting == False and round_over == False and has_split == False:
        if len(user_hand) == 2:
            if blackjack_deck[user_hand[0]] == blackjack_deck[user_hand[1]]:
                if money >= bet:
                    show_split = True
    

    #Loading the background
    screen.blit(background, (0, 0))

    # Player cards
    if has_split:   #NEW: two hands side by side
        for i, card in enumerate(first_hand):
            screen.blit(card_image(card), (520 + i * 40, 508))
        for i, card in enumerate(split_hand):
            screen.blit(card_image(card), (900 + i * 40, 508))
    #Draw a gold box around the hand that is being played
        if not round_over:
            if active_hand == 0:
                pygame.draw.rect(screen, (255, 215, 0), (510, 498, 340, 200), 3)
            else:
                pygame.draw.rect(screen, (255, 215, 0), (890, 498, 340, 200), 3)
    else:
        for i, card in enumerate(user_hand):
            screen.blit(card_image(card), (685 + i * 130, 508))
    # Dealer cards (second card hidden until the round ends)
    for i, card in enumerate(dealer_hand):
        if i == 1 and not round_over:
            screen.blit(card_back, (685 + i * 130, 150))
        else:
            screen.blit(card_image(card), (685 + i * 130, 150))
    
    #Tracking the mouse position
    mouse_pos = pygame.mouse.get_pos()

    # Buttons
    for rect, text, text_rect in [(Hit, hit_text, hit_text_rect),
                                  (Stand, stand_text, stand_text_rect),
                                  (Deal, deal_text, deal_text_rect)]:

        #If the mouse hovers over the button, it will change colors
        if rect.collidepoint(mouse_pos):
            current_color=hover_color
        else:
            current_color=normal_color

        pygame.draw.rect(screen, (current_color), rect, 4)
        screen.blit(text, text_rect)

    if show_double:

        if Double.collidepoint(mouse_pos):
            current_color=hover_color
        else:
            current_color=normal_color

        pygame.draw.rect(screen, (current_color), Double, 4)
        screen.blit(double_text, double_text_rect)

    if show_split:
        if Split.collidepoint(mouse_pos):
            current_color=hover_color
        else:
            current_color=normal_color
        pygame.draw.rect(screen, (current_color), Split, 4)
        screen.blit(split_text, split_text_rect)
    # Totals, score and result message
    if has_split:
        total_text = font.render(f"Hand 1: {hand_value(first_hand)}", True, (255, 255, 255))
        screen.blit(total_text, (520, 460))
        total_text = font.render(f"Hand 2: {hand_value(split_hand)}", True, (255, 255, 255))
        screen.blit(total_text, (900, 460))
    elif len(user_hand) > 0:
        total_text = font.render(f"Your total: {hand_value(user_hand)}", True, (255, 255, 255))
        screen.blit(total_text, (685, 460))
    score_text = font.render(f"You {userwins} - {dealerwins} Dealer", True, (255, 255, 255))
    screen.blit(score_text, (40, 40))

    #show the player's money and bet
    money_text = font.render(f"Money: ${money}", True, (255, 255, 255))
    screen.blit(money_text, (40, 90))
    if betting == False:
        if has_split:
            if active_hand == 0:
                bet_label = f"Bet: ${bet} + ${split_bet}"
            else:
                bet_label = f"Bet: ${first_bet} + ${bet}"
        else:
            bet_label = f"Bet: ${bet}"
        bet_text = font.render(bet_label, True, (255, 255, 255))
        screen.blit(bet_text, (40, 140))

    #the screen where the player types their bet
    if betting:
        if bet_error != "":
            hint_string = bet_error
        else:
            hint_string = f"Type your bet and press Enter ($1 - ${money})"
        hint = font.render(hint_string, True, (255, 215, 0))
        screen.blit(hint, hint.get_rect(center=(800, 125)))
        prompt = font.render(f"Your bet: ${bet_input}", True, (255, 255, 255))
        screen.blit(prompt, prompt.get_rect(center=(800, 430)))

    if message:
        msg = font.render(message, True, (255, 215, 0))
        screen.blit(msg, msg.get_rect(center=(800, 400)))
        
    pygame.display.update()

    #if the player is out of money, show a message for 3 seconds and then end the game
    if bankrupt:
        broke = font.render("You're bankrupt! Game over.", True, (255, 60, 60))
        screen.blit(broke, broke.get_rect(center=(800, 360)))
        pygame.display.update()
        pygame.time.wait(3000)
        running = False
        
    pygame.display.update()
    clock.tick(60)

pygame.mixer.music.stop()
pygame.quit()

#Setting up piechart to display win to lose ratio
piechart = []
piechart.append(userwins)
piechart.append(dealerwins)
piechart.append(ties)
mylabels=['User Wins', 'Dealer Wins', 'Ties']
plt.pie(piechart, labels=mylabels)
plt.axis('equal')
plt.title('User Vs. Dealer Wins')
plt.show()

rounds = range(len(money_overtime))
plt.plot(rounds, money_overtime, color='blue' )

plt.xlabel('Rounds Played')
plt.ylabel('Money ($)')
plt.title("Money Over Time")
plt.show()
    
