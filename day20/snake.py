import turtle

START_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.length = len(self.segments)

    def create_snake(self):
        """Creates a new snake made up by squares at locations set in the START_POSITIONS list."""
        for i in range(len(START_POSITIONS)):
            self.segments.append(turtle.Turtle(shape="square"))
            self.segments[i].color("white")
            self.segments[i].penup()
            self.segments[i].setpos(START_POSITIONS[i])

    def move(self):
        """Moves the snake forward by the distance set in MOVE_DISTANCE."""
        for i in range(self.length - 1, 0, -1):
            self.segments[i].setx(self.segments[i - 1].xcor())
            self.segments[i].sety(self.segments[i - 1].ycor())
        self.head.forward(MOVE_DISTANCE)

    def up(self):
        """Turn the snake towards the top of the screen."""
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        """Turn the snake towards the bottom of the screen."""
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        """Turn the snake towards the left side of the screen."""
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        """Turn the snake towards the right side of the screen."""
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
