import turtle

MOVE_DISTANCE = 20


class Paddle(turtle.Turtle):
    def __init__(self, side=""):
        """Creates a paddle. Defaults to the right side, unless "left" is specified."""
        super().__init__()
        self.x_pos = int(self.getscreen().window_width() * 45 / 100)
        if side == "left":
            self.x_pos *= -1
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_len=5)
        self.penup()
        self.speed(0)
        self.setheading(90)
        self.setpos(self.x_pos, 0)

    def move_up(self):
        """Moves the paddle up."""
        self.forward(MOVE_DISTANCE)

    def move_down(self):
        """Moves the paddle down."""
        self.backward(MOVE_DISTANCE)
