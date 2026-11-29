BACKGROUND_COLOR = "#B1DDC6"
from tkinter import *
from tkinter import messagebox
import pandas as pd
import random
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
IMAGES_DIR = BASE_DIR / "images"

try:

    df_csv = pd.read_csv(DATA_DIR / "words_to_learn.csv")
except FileNotFoundError:
    original_data = pd.read_csv(DATA_DIR / "french_words.csv")
    dict_csv = original_data.to_dict(orient="records")
else:
    dict_csv = df_csv.to_dict(orient="records")
current_card = {}

# ---------------------------- CHANGE WORD ------------------------------- #
def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    
    current_card = random.choice(dict_csv)
    canvas.itemconfig(card_title, text="French", fill = "black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(card_image, image=flashcard_front_image)
    flip_timer = window.after(3000, func=flip_card)


def flip_card():

    canvas.itemconfig(card_image, image=flashcard_back_image)
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")

def is_know():
    dict_csv.remove(current_card)
    data = pd.DataFrame(dict_csv)
    data.to_csv(DATA_DIR / "words_to_learn.csv", index=False)
    next_card()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()   
window.title("Flashcards")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer= window.after(3000, func=flip_card)

flashcard_front_image = PhotoImage(file=IMAGES_DIR / "card_front.png")
flashcard_back_image = PhotoImage(file=IMAGES_DIR / "card_back.png")
canvas = Canvas(width=800, height=525, bg=BACKGROUND_COLOR, highlightthickness=0)
card_image = canvas.create_image(400,263,image=flashcard_front_image)
card_title =canvas.create_text(400, 150, text="", font=("Arial", 40, "italic"))
card_word = canvas.create_text(400, 263, text="",font=("Arial", 60, "bold"))
canvas.grid(row=0, column=0, columnspan=2)

right_image = PhotoImage(file=IMAGES_DIR / "right.png")
right_button = Button(image=right_image, highlightthickness=0, command=is_know)
right_button.grid(row=1, column=1)

wrong_image = PhotoImage(file=IMAGES_DIR / "wrong.png")
wrong_button = Button(image=wrong_image, highlightthickness=0, command=next_card)
wrong_button.grid(row=1, column=0)

next_card()

window.mainloop()