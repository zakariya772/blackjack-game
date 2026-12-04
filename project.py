import random
cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]

def dealer_cards():
    return random.sample(cards,2)

burst_value = 21
ace = 11

def only_player_result(p_cards,c_cards,p_result):
    print(f"player cards: {p_cards}, current score: {p_result}")
    print(f"Computer first's card: {c_cards[0]}")

def both_result(p_cards,c_cards,p_result,c_result):
    print(f"player cards: {p_cards}, current score: {p_result}")
    print(f"computer cards : {c_cards}, current score: {c_result}")



def sum_cards(cards):
    return sum(cards)

def calculate_score (cards):
    result = sum_cards(cards)
    for index,card in enumerate(cards):
        if result > 21 and card == ace:
            cards[index] = 1
            result = sum_cards(cards)
    return result

def is_blackjack(cards,result):
    return result == burst_value and ace in cards and 10 in cards and len(cards) == 2

def computer_turn(p_cards,c_cards,p_result,c_result):
    while c_result < 17:
        random_num = random.randint(0,len(cards)-1)
        c_cards.append(cards[random_num])
        c_result = calculate_score(c_cards)
    return c_result


def blackJack_game():
    while True:
        question = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
        if question == "y":
            player_cards = dealer_cards()
            computer_cards = dealer_cards()
            player_result = calculate_score(player_cards)
            computer_result = calculate_score(computer_cards)
            player_blackjack = is_blackjack(player_cards,player_result)
            computer_blackjack  = is_blackjack(computer_cards,computer_result)
            if player_blackjack and computer_blackjack:
                both_result(player_cards,computer_cards,player_result,computer_result)
                print("Both have Blackjack. Draw!")
                continue

            elif player_blackjack:
                both_result(player_cards,computer_cards,player_result,computer_result)
                print("You won a blackJack 🔥😊.")
                continue

            elif computer_blackjack:
                both_result(player_cards,computer_cards,player_result,computer_result)
                print("Lose, opponent has Blackjack 😱")
                continue

            only_player_result(player_cards,computer_cards,player_result)
            while player_result < 21:
                hit_a_card = input("Type 'y' to get another card, type 'n' to pass: ")
                if hit_a_card == "y":
                    random_num = random.randint(0,len(cards)-1)
                    player_cards.append(cards[random_num])
                    player_result = calculate_score(player_cards)
                    only_player_result(player_cards,computer_cards,player_result)
                elif hit_a_card == "n":
                    break
                else:
                    print("Invalid input. Please enter 'y' or 'n'.")
                    continue

            if player_result > burst_value:
                print("You went over. You lose 😭")
                continue

            computer_result = computer_turn(player_cards,computer_cards,player_result,computer_result)
            both_result(player_cards,computer_cards,player_result,computer_result)

            if computer_result > burst_value:
                print("opponent went over. You win.")
                continue

            if computer_result > player_result:
                print("you loose 😔")
                continue

            elif computer_result == player_result:
                print("Draw 🙃")
                continue
    
            elif computer_result < player_result:
                print("You win")
                continue

        elif question == "n":
            print("thanks 😊 for playing the blackJack game.")
            return  
        else:
            print("player response should be either 'y' or 'n'.")
            continue

blackJack_game()
    
    

        
