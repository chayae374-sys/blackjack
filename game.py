import random


shapes_kings = {
    11:"J",
    12:"Q",
    13:"K",
    1:"A"
}

def create_deck():
    deck = []
    shapes = ["H","D","C","S"]
    for i in range(1,14):
        for shape in shapes:
            card = (shapes_kings.get(i,i),shape)     
            deck.append(card)
    random.shuffle(deck)
    return deck


def deal_cards(deck):
    cards = [deck.pop(0) for i in range(2)]
    return cards

def check_total(cards):
    new_cards = []
    aces = 0
    
    for card in cards:
        if card[0] in ["J","Q","K"]:
            new_cards.append(10)
        elif card[0] == 'A':
            aces += 1
        else: new_cards.append(card[0])
        
    for _ in range(aces):
        if sum(new_cards) + 11 > 21:
            new_cards.append(1)
        else: new_cards.append(11)
    
    return sum(new_cards)


def draw_card(deck,cards):
    card = deck.pop(0)
    cards.append(card)
    return cards

def player_turn(deck,player):
    player_total = check_total(player)
    print(f"Your hand: {player}| Total: {player_total}")
    user_choise = None
    while player_total < 21 :
        user_choise = input("choose: draw or stand [d/s] \n").lower()
        if user_choise == "s":
           break 
        elif user_choise == "d":
            cards = draw_card(deck,player)
            print(f"You drew: {cards[-1]}")
            player_total = check_total(cards)
            print(f"Your hand:{cards} | Total:{player_total}")
       
    return player_total
        
def computer_turn(deck,computer):
    print("Computer's turn")
    total = 0
    while total <= 17:
        total = check_total(computer)
        if total == 21:
            break
        # print(f"Computer hand: {computer}| Total: {total}")
        cards = draw_card(deck,computer)
        print(f"Computer draws: {cards[-1]}")
        total = check_total(cards)
        print(f"Computer's hand: {cards}| Total: {total}")
        if total > 21:
            break
    return total
        
def check_winner(player_total,computer_total):
    if player_total > 21:
        return "computer"
    elif computer_total > 21:
        return "player"
    elif player_total <= 21 and player_total > computer_total:
        return "player"
    elif computer_total <= 21 and computer_total > player_total:
         return "computer"
    else: return "draw"

