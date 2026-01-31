import pandas as pd
import random

DATA_FILE = "./data/french_words.csv"
SAVE_FILE = "./data/words_to_learn.csv"


class Deck:

    def __init__(self, from_lan, to_lan):
        self.from_lan = from_lan
        self.to_lan = to_lan
        self.deck = []
        self.load_file(self.from_lan, self.to_lan)
        self.card_count = len(self.deck)
        self.current_card_index = 0
        self.shuffle_cards()
        self.current_card = self.deck[self.current_card_index]

    def load_file(self, from_lan, to_lan):
        """Loads the data, from the save file if it exists."""
        try:
            save_data = pd.read_csv(SAVE_FILE)
        except FileNotFoundError:
            original = pd.read_csv(DATA_FILE)
            self.deck = [{from_lan: row[0], to_lan: row[1]} for row in original.values]
        else:
            self.deck = [{from_lan: row[0], to_lan: row[1]} for row in save_data.values]

    def shuffle_cards(self):
        """Shuffles all cards in the deck."""
        random.shuffle(self.deck)

    def next_card(self):
        """Moves to the next card in the deck."""
        if self.card_count > 0:
            if self.current_card_index < self.card_count - 1:
                self.current_card_index += 1
            else:
                self.shuffle_cards()
                self.current_card_index = 0
            self.current_card = self.deck[self.current_card_index]

    def remove_card(self):
        """Removes the current card from the deck."""
        if self.current_card in self.deck:
            self.deck.remove(self.current_card)
            self.card_count = len(self.deck)
        if self.card_count > 0:
            df = pd.DataFrame(self.deck)
        else:
            df = pd.DataFrame({self.from_lan: ["DECK"], self.to_lan: ["COMPLETE"]})
        df.to_csv(SAVE_FILE, index=False)
