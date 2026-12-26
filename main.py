import tkinter as tk
from tkinter import messagebox as mb
from tkinter import PhotoImage
import random

# Color Constants
DARK_GREY = "#777b7d"
YELLOW = "#c9b458"
GREEN = "#6aaa64"
LIGHT_GREY = "#d3d6da"
WHITE = "#ffffff"
BLACK = "#000000"
RED = "#ee4b2b"
OFFWHITE = "#f0f0f0"

# Load word bank from file
def load_wordbank(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f]

# Generate a random word from the word bank
def generate_random_word(wordbank):
    return random.choice(wordbank)

# Initialize game variables
wordbank = load_wordbank('assets/wordbank.txt')
current_column = 0
current_row = 0
guess = []
total_rows = 6
total_columns = 5
random_word = generate_random_word(wordbank)
level_counter = 1

# Initialize letter colors
letter_colors = {letter: OFFWHITE for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}

# Function to add a letter to the current guess
def add_input(letter):
    global current_column
    if current_column < total_columns:
        labels[current_row][current_column].config(text=letter)
        current_column += 1
        guess.append(letter)

# Function to delete the last letter from the current guess
def delete():
    global current_column
    if current_column > 0:
        current_column -= 1
        labels[current_row][current_column].config(text="")
        guess.pop()

# Update keyboard colors based on the user's guess
def update_keyboard_colors(user_guess, random_word):
    global letter_colors

    for i in range(len(user_guess)):
        if user_guess[i] == random_word[i]:
            letter_colors[user_guess[i]] = GREEN
        elif user_guess[i] in random_word:
            if letter_colors[user_guess[i]] != GREEN:
                letter_colors[user_guess[i]] = YELLOW
        else:
            if letter_colors[user_guess[i]] not in (GREEN, YELLOW):
                letter_colors[user_guess[i]] = RED

    for button in keyboard:
        letter = button.cget("text")
        button.config(bg=letter_colors[letter])

# Update the level display
def update_level_display():
    level.config(text=f'LEVEL {level_counter}', bg=WHITE, font=("Consolas", 15, "bold"), fg=BLACK)

# Handle the enter action for submitting a guess
def enter():
    global guess, current_column, current_row, random_word, level_counter
    user_guess = ''.join(guess).upper()
    random_word_upper = random_word.strip().upper()

    if len(user_guess) < 5:
        mb.showerror("", "Your guess should be five letters long.")
        return

    if user_guess == random_word_upper:
        for i in range(len(user_guess)):
            labels[current_row][i].config(bg=GREEN)
        ask = mb.askyesno("Congratulations!", "You've guessed the word!\nDo you still want to play?")
        if ask:
            level_counter += 1
            update_level_display()
            reset_game()
        else:
            warning = mb.askyesno("Warning", "You will lose you progress.\nDo you really want to quit?", icon = 'warning')
            if warning:
                root.destroy()
            else:
                reset_game()
                level_counter += 1
                update_level_display()
        return

    for i in range(len(user_guess)):
        if user_guess[i] == random_word_upper[i]:
            labels[current_row][i].config(bg=GREEN)
        elif user_guess[i] in random_word_upper:
            labels[current_row][i].config(bg=YELLOW)
        else:
            labels[current_row][i].config(bg=RED)

    update_keyboard_colors(user_guess, random_word_upper)

    guess.clear()
    current_column = 0
    current_row += 1

    if current_row >= total_rows:
        ask2 = mb.askyesno("Game Over!", f"The hidden word was {random_word_upper}\nDo you still want to play?")
        if ask2:
            reset_game()
            update_level_display()
        else:
            warning = mb.askyesno("Warning", "You will lose you progress.\nDo you really want to quit?", icon = 'warning')
            if warning:
                root.destroy()
            else:
                reset_game()
                update_level_display()

# Reset the game for a new level
def reset_game():
    global guess, current_column, current_row, random_word
    guess.clear()
    current_column = 0
    current_row = 0
    random_word = generate_random_word(wordbank)

    for row in labels:
        for label in row:
            label.config(text="", bg=OFFWHITE)

    global letter_colors
    letter_colors = {letter: OFFWHITE for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"}

    for button in keyboard:
        letter = button.cget("text")
        button.config(bg=letter_colors[letter])

# Initialize the main application window
root = tk.Tk()
root.config(bg=WHITE)
root.title('Vordle!')
root.iconbitmap('assets/vordleicon.ico')

# Create menu frame
menu_frame = tk.LabelFrame(root, bd=0, bg=WHITE)
menu_frame.pack(anchor='n')
img = PhotoImage(file="assets/vordle.png")
img.subsample(2, 2)
header = tk.Label(menu_frame, image=img, bd=0)
header.grid(row=0, column=3, columnspan=3)
level = tk.Label(menu_frame, text=f'LEVEL {level_counter}', bg=WHITE, font=("Consolas", 15, "bold"), fg=BLACK)
level.grid(row=1, column=4)

# Create entry frame for guesses
entry_frame = tk.LabelFrame(root, bd=0)
entry_frame.pack(expand=True)
labels = []
for row in range(total_rows):
    row_labels = []
    for col in range(total_columns):
        label = tk.Label(entry_frame, font=("Consolas", 10, "bold"),
                        text="",
                        width=8,
                        height=4,
                        bg=OFFWHITE,
                        borderwidth=2,
                        relief="ridge")
        label.grid(row=row, column=col)
        row_labels.append(label)
    labels.append(row_labels)

# On-screen keyboard
keyboard_frame = tk.LabelFrame(root, bd=0)
keyboard_frame.pack(side=tk.BOTTOM, padx=10, pady=20)

keyboard = []
buttons = "QWERTYUIOPASDFGHJKLZXCVBNM"
for i, letter in enumerate(buttons):
    button = tk.Button(keyboard_frame, text=letter, font=('Consolas', 10, 'bold'), relief='groove', padx=20, pady=15,
                    command=lambda l=letter: add_input(l))
    button.grid(row=i // 10, column=i % 10)
    keyboard.append(button)

# Delete and enter buttons
delete_button = tk.Button(keyboard_frame, text="DELETE", font=('Consolas', 10, 'bold'), relief='groove', padx=30, pady=15,
                        command=delete)
delete_button.grid(row=2, column=6, columnspan=2)

enter_button = tk.Button(keyboard_frame, text="ENTER", font=('Consolas', 10, 'bold'), relief='groove', padx=33, pady=15,
                        command=enter)
enter_button.grid(row=2, column=8, columnspan=2)

root.mainloop()
