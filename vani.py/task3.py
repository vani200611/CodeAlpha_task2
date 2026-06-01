from tkinter import *
from music21 import stream, note
import random

# function to generate music
def generate_music():

    # create music stream
    music = stream.Stream()

    # music notes
    notes_list = [
        'C4', 'D4', 'E4',
        'F4', 'G4', 'A4',
        'B4'
    ]

    # generate random notes
    for i in range(25):

        random_note = random.choice(notes_list)

        music_note = note.Note(random_note)

        music.append(music_note)

    # save midi file
    music.write(
        'midi',
        fp='generated_music.mid'
    )

    # show success message
    result_label.config(
        text="Music Generated Successfully!\nFile Saved as generated_music.mid"
    )

# clear message
def clear_text():

    result_label.config(text="")

# exit app
def close_app():
    root.destroy()

# GUI window
root = Tk()

root.title("AI Music Generator")

root.geometry("650x500")

root.config(bg="white")

# heading
Label(
    root,
    text="AI Music Generator",
    font=("Arial", 20, "bold"),
    bg="white",
    fg="darkblue"
).pack(pady=20)

# information
Label(
    root,
    text="Generate Random Music Notes using Artificial Intelligence",
    font=("Arial", 11),
    bg="white"
).pack()

# notes info
Label(
    root,
    text=
    "Music Notes Used:\n"
    "C4  D4  E4  F4  G4  A4  B4",
    font=("Arial", 12),
    bg="white"
).pack(pady=20)

# generate button
Button(
    root,
    text="Generate Music",
    command=generate_music,
    bg="lightblue",
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=10)

# clear button
Button(
    root,
    text="Clear",
    command=clear_text,
    bg="lightyellow",
    width=20
).pack(pady=5)

# exit button
Button(
    root,
    text="Exit",
    command=close_app,
    bg="lightcoral",
    width=20
).pack(pady=5)

# result label
result_label = Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="white",
    fg="green"
)

result_label.pack(pady=30)

# footer
Label(
    root,
    text="CodeAlpha AI Internship Project",
    font=("Arial", 10),
    bg="white"
).pack(side=BOTTOM, pady=10)

root.mainloop()