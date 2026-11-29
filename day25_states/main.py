import pandas
import turtle
from turtle import Turtle
from pathlib import Path

BASE_DIR = Path(__file__).parent


screen = turtle.Screen()
screen.title("U.S States Game")
image = str(BASE_DIR / "us-states-game" / "blank_states_img.gif")

turtle.addshape(image)
turtle.shape(image)
data = pandas.read_csv(BASE_DIR / "us-states-game" / "50_states.csv")
all_states = data.state.to_list()
guessed_states = []


while len(guessed_states) < len(all_states):
    answer_state = screen.textinput(title= f"{len(guessed_states)}/50 Guessed states", prompt="What's another state name? ").title()

    if answer_state in guessed_states:
        pass
    elif answer_state == "Exit":
        break
    elif answer_state in all_states:
        t = Turtle()
        t.hideturtle()
        t.color("blue")
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(answer_state)
        guessed_states.append(answer_state)

missign_states = []
for state in all_states:
    if state not in guessed_states:
        missign_states.append(state)
print(missign_states)
new_data = pandas.DataFrame(missign_states)
new_data.to_csv(BASE_DIR / "missing_states.csv")

screen.exitonclick()