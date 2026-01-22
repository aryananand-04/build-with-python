# Pong

import turtle
import time

from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard


WIDTH = 800
HEIGHT = 600
x_range = int(WIDTH / 2) - 55
y_range = int(HEIGHT / 2) - 20

screen = turtle.Screen()
screen.setup(width=WIDTH, height=HEIGHT)
screen.title("Pong")
screen.bgcolor("black")
screen.tracer(0)

scoreboard = Scoreboard()
right_paddle = Paddle()
left_paddle = Paddle(side="left")
ball = Ball()

screen.listen()
screen.onkey(right_paddle.move_up, "Up")
screen.onkey(right_paddle.move_down, "Down")
screen.onkey(left_paddle.move_up, "w")
screen.onkey(left_paddle.move_down, "s")

game_is_over = False
while not game_is_over:
    screen.update()
    time.sleep(ball.move_speed)
    ball.move()

    if ball.ycor() < -y_range or ball.ycor() > y_range:
        ball.wall_bounce()

    if x_range - ball.xcor() < 10 and ball.xcor() < x_range + 20 and abs(right_paddle.ycor() - ball.ycor()) < 50:
        ball.paddle_bounce()
    elif abs(x_range + ball.xcor()) < 10 and ball.xcor() > -x_range - 20 and abs(left_paddle.ycor() - ball.ycor()) < 50:
        ball.paddle_bounce()

    if ball.xcor() > WIDTH / 2 + 30:
        scoreboard.add_one_left()
        ball.reset_position()
    elif ball.xcor() < WIDTH / -2 - 30:
        scoreboard.add_one_right()
        ball.reset_position(side="left")

    if scoreboard.left_score == 5 or scoreboard.right_score == 5:
        game_is_over = True

scoreboard.game_over()

screen.exitonclick()
