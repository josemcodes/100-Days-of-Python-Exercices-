import time
from turtle import Screen
from player import Player
from car_manager import CarManager, STARTING_MOVE_DISTANCE, MOVE_INCREMENT
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.tracer(0)

turtle = Player()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(turtle.go_up, "Up")

game_is_on = True
cars = []
current_car_speed = STARTING_MOVE_DISTANCE
while game_is_on:
    screen.update()
    time.sleep(0.1)
    if random.randint(1, 6) == 2:
        cars.append(CarManager(current_car_speed))
    for car in cars:
        car.car_move()

    if turtle.ycor() >= 280:
        
        turtle.refresh()
        scoreboard.update_score()
        current_car_speed += MOVE_INCREMENT

    for car in cars:
        if car.distance(turtle) < 20:
            scoreboard.game_over()
            game_is_on = False
    for car in cars:
        if car.xcor() <= -300:
            car.hideturtle()
    cars = [car for car in cars if car.xcor() > -300]

screen.exitonclick()
