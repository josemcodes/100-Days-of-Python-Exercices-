from turtle import Turtle
import random
from scoreboard import Scoreboard
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager(Turtle):
    def __init__(self, speed):
        super().__init__()

        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=2)
        self.color(random.choice(COLORS))
        self.goto(240, random.randint(-240, 260))
        self.x_move = speed

    def car_move(self):

        new_x = self.xcor() - self.x_move
        self.goto(new_x, self.ycor())

    pass
