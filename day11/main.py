# Blackjack

import random

import art


def draw_card(count):
    card_deck = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    drawn_cards = []
    for _ in range(count):
        drawn_cards.append(random.choice(card_deck))
    return drawn_cards


def calculate_score(card_list):
    temp_card_list = card_list.copy()
    temp_card_list.sort(reverse=True)
    score = 0
    if temp_card_list == [11, 10]:
        return score
    else:
        score = sum(temp_card_list)
        while score > 21 and temp_card_list[0] == 11:
            temp_card_list.pop(0)
            temp_card_list.append(1)
            score = sum(temp_card_list)
        return score


def display_score(player_list, game_over):
    if player_list[0]["has_blackjack"]:
        print(f"Dealer's cards: {format_cards(player_list[0]['cards'])} BLACKJACK!")
    elif game_over:
        print(f"Dealer's cards: {format_cards(player_list[0]['cards'])} Score: {player_list[0]['score']}")
    else:
        print(f"Dealer's first card: {format_cards(player_list[0]['revealed_cards'])} Score: ??")

    if player_list[1]["has_blackjack"]:
        print(f"Your cards: {format_cards(player_list[1]['cards'])} BLACKJACK!")
    else:
        print(f"Your cards: {format_cards(player_list[1]['cards'])} Score: {player_list[1]['score']}")


def format_cards(card_list):
    formatted_list = []
    for val in card_list:
        if val == 11:
            formatted_list.append("[A]")
        else:
            formatted_list.append(f"[{val}]")
    return "".join(formatted_list)


def play():
    dealer = {
        "cards": [],
        "revealed_cards": [],
        "score": 0,
        "has_blackjack": False,
    }
    player = {
        "cards": [],
        "score": 0,
        "has_blackjack": False,
    }
    all_players = [dealer, player]

    is_game_over = False

    for p in all_players:
        p["cards"] = draw_card(2)
        p["score"] = calculate_score(p["cards"])
        if p["score"] == 0:
            p["has_blackjack"] = True
    all_players[0]["revealed_cards"] = [all_players[0]["cards"][0]]

    if dealer["has_blackjack"] or player["has_blackjack"]:
        is_game_over = True

    if not is_game_over:
        player_done = False
        while not player_done:
            display_score(all_players, is_game_over)
            print("\nType \"y\" to get another card, type \"n\" to pass.")
            card_choice = input("> ")
            if card_choice == "y":
                print("You draw a card.\n")
                player["cards"].extend(draw_card(1))
                player["score"] = calculate_score(player["cards"])
                if player["score"] > 21:
                    player_done = True
                    is_game_over = True
            else:
                player_done = True

    if not is_game_over:
        while dealer["score"] < 17:
            print("The dealer draws a card.\n")
            dealer["cards"].extend(draw_card(1))
            dealer["score"] = calculate_score(dealer["cards"])

    is_game_over = True
    display_score(all_players, is_game_over)

    if dealer["has_blackjack"] and not player["has_blackjack"]:
        print("\nDealer has a blackjack, DEALER wins.\n")
    elif dealer["has_blackjack"] and player["has_blackjack"]:
        print("\nYou both have a blackjack, it's a tie!\n")
    elif player["has_blackjack"]:
        print("\nYou have a blackjack, YOU win.\n")
    elif dealer["score"] > 21:
        print("\nDealer went over. YOU win.\n")
    elif player["score"] > 21:
        print("\nYou went over. DEALER wins.\n")
    elif player["score"] == dealer["score"]:
        print("\nIt's a tie!\n")
    elif player["score"] > dealer["score"]:
        print("\nYOU win.\n")
    else:
        print("\nDEALER wins.\n")


while True:
    print(art.logo)
    play()
    print("Do you want to to play another round?")
    quit_choice = input("> ")
    if quit_choice != "y":
        break
    print("\n" * 100)

print("Thanks for playing!")
