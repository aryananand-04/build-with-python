from game_engine import GameEngine


def main():
    game = GameEngine(p1_name="Player 1", p2_name="Player 2")
    game.start()

    while True:
        while game.round_in_progress():
            game.print_board()
            game.next_move()

        print("Do you want to play another round? (y/n)")
        if input("> ").lower() == "n":
            break
        game.new_round()

    game.print_score(final=True)
    print("\nGoodbye.")


if __name__ == "__main__":
    main()
