from game import *

def main():
    print("=== Blackjack ===")
    deck = create_deck()
    player = deal_cards(deck)
    computer = deal_cards(deck)
    player_total = player_turn(deck,player)
    if player_total > 21:
        print("You busted ! The computer won.")
        return
    computer_total = computer_turn(deck,computer)
    print(f"Final score: You {player_total} | Computer {computer_total}")
    winner = check_winner(player_total,computer_total)
    if winner == "player" : print("You win")
    elif winner == "computer": print("The computer won")
    else: print("It's a draw")
    
if __name__ == "__main__":
    main()
    
    
    
    
    
