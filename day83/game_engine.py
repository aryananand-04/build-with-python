import art

PLAYERS = ("P1", "P2")
MARKS = ("x", "o", " ")
COORDINATES = {
    "A1": 0, "B1": 1, "C1": 2,
    "A2": 3, "B2": 4, "C2": 5,
    "A3": 6, "B3": 7, "C3": 8
}


class GameEngine:
    def __init__(self, p1_name=PLAYERS[0], p2_name=PLAYERS[1]):
        self._players = (p1_name, p2_name)
        self._score = [0, 0]
        self._board = []
        self._round = 0
        self._turn = 0
        self._in_progress = False

    def start(self):
        self.new_round()
        print(art.logo)

    def new_round(self):
        self._round += 1
        self._board = [2, 2, 2, 2, 2, 2, 2, 2, 2]
        self._turn = 0
        self._in_progress = True

    def round_in_progress(self):
        return self._in_progress

    def print_score(self, final=False):
        if final:
            print(f"# FINAL SCORE after {self._round} round(s)")
        else:
            print(f"# SCORE: Round #{self._round}")
        print(f"# {self._players[0]}: {self._score[0]}")
        print(f"# {self._players[1]}: {self._score[1]}")

    def print_board(self):
        self.print_score()
        print(art.board.format(*[MARKS[field] for field in self._board]))

    def next_move(self):
        winner = self._check_winner()
        if winner is not None:
            if winner == -1:
                print("It's a tie!")
            else:
                print(f"{self._players[winner]} wins!")
        else:
            print(f"{self._players[self._turn]} ({MARKS[self._turn]}) what's your move?")
            new_index = self._get_input()
            self._board[new_index] = self._turn
            if self._turn == 0:
                self._turn = 1
            else:
                self._turn = 0

    def _get_input(self):
        while True:
            raw_input = input("> ").upper()
            if raw_input not in COORDINATES:
                print("Please choose a valid field (e.g. A1, B2, C3, etc.)")
            else:
                chosen_index = COORDINATES[raw_input]
                if self._board[chosen_index] != 2:
                    print("Please choose a blank field.")
                else:
                    return chosen_index

    def _check_winner(self):
        winner = None
        for player in [0, 1]:
            for i in [0, 3, 6]:
                if player == self._board[i] == self._board[i + 1] == self._board[i + 2]:
                    winner = player
            for i in [0, 1, 2]:
                if player == self._board[i] == self._board[i + 3] == self._board[i + 6]:
                    winner = player
            if player == self._board[0] == self._board[4] == self._board[8] or \
                    player == self._board[2] == self._board[4] == self._board[6]:
                winner = player
        if winner is not None:
            self._score[winner] += 1
            self._in_progress = False
        elif 2 not in self._board:
            winner = -1
            self._in_progress = False
        return winner
