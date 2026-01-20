# Snake Game Part 1

import turtle
import time

from snake import Snake


GAME_SPEED = 5

wait_time = (11 - GAME_SPEED) / 30

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.title("Unfinished Snake Game (Part 1)")
screen.bgcolor("black")
screen.tracer(0)

snake = Snake()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

cycle = 0
while cycle < 50:
    screen.update()
    time.sleep(wait_time)
    snake.move()
    cycle += 1

screen.exitonclick()
