import random

from flask import Flask

NUM_FROM = 1
NUM_TO = 10

app = Flask(__name__)


def get_number():
    return random.randint(NUM_FROM, NUM_TO)


def reset_game():
    game_state["target"] = get_number()
    game_state["guesses"] = 0
    game_state["is_over"] = False


@app.route('/')
def start():
    if game_state["is_over"]:
        reset_game()
    return f'<h1 style="color: #2C3A47">I\'m thinking of a number between {NUM_FROM} and {NUM_TO}.</h1>' \
           '<img src="https://media.giphy.com/media/l3nWhI38IWDofyDrW/giphy.gif" alt="Thinking animation">' \
           '<p>Enter your guess to the end of website address, e.g. /5 to guess "5".</p>'


@app.route('/reset')
def reset():
    reset_game()
    return '<h2 style="color: #2C3A47">The secret number has been reset.</h2>'


@app.route('/<int:guess>')
def evaluate_guess(guess):
    if game_state["is_over"]:
        return f'<h2 style="color: #B33771">The game is already over!</h2>' \
               f'<p>Access the main page or /reset to reset the game if you want to play again.</p>'
    else:
        game_state["guesses"] += 1
        if guess < NUM_FROM or guess > NUM_TO:
            return f'<h2 style="color: #F97F51">Invalid guess!</h2>' \
                   f'<p>The secret number is between {NUM_FROM} and {NUM_TO}.</p>'
        elif guess == game_state["target"]:
            game_state["is_over"] = True
            return f'<h2 style="color: #EAB543">Correct!</h2>' \
                   f'<img src="https://media.giphy.com/media/9xt1MUZqkneFiWrAAD/giphy.gif" alt="Winner animation">' \
                   f'<p>Congratulations! It took you {game_state["guesses"]} guesses.</p>' \
                   f'<p>Access the main page or /reset to reset the game if you want to play again.</p>'
        elif guess < game_state["target"]:
            return f'<h2 style="color: #58B19F">Too low!</h2>' \
                   f'<img src="https://media.giphy.com/media/jD4DwBtqPXRXa/giphy.gif" alt="Too low animation">'
        else:
            return f'<h2 style="color: #3B3B98">Too high!</h2>' \
                   f'<img src="https://media.giphy.com/media/73h3LBWraONTW/giphy.gif" alt="Too high animation">'


game_state = {
    "target": 0,
    "guesses": 0,
    "is_over": True
}

if __name__ == "__main__":
    app.run(debug=True)
