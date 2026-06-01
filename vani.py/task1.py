from tkinter import *
from googletrans import Translator

translator = Translator()

# translate function
def translate_to_hindi():

    # get all lines
    lines = input_text.get("1.0", END).splitlines()

    # clear old output
    output_text.delete("1.0", END)

    # translate line by line
    for line in lines:

        if line.strip() != "":

            translated = translator.translate(
                line,
                src="en",
                dest="hi"
            )

            output_text.insert(
                END,
                translated.text + "\n"
            )

# clear function
def clear_text():

    input_text.delete("1.0", END)
    output_text.delete("1.0", END)

# main window
root = Tk()
root.title("English to Hindi Translator")
root.geometry("650x500")

# heading
Label(
    root,
    text="English to Hindi Translator",
    font=("Arial", 18, "bold")
).pack(pady=10)

# input label
Label(
    root,
    text="Enter English Sentences"
).pack()

# input box
input_text = Text(root, height=8, width=60)
input_text.pack()

# sample sentences
input_text.insert(
    END,
    "Hello\n"
    "Good Morning\n"
    "How are you?\n"
    "Welcome to CodeAlpha Internship"
)

# translate button
Button(
    root,
    text="Translate",
    command=translate_to_hindi,
    bg="lightblue",
    width=20
).pack(pady=10)

# clear button
Button(
    root,
    text="Clear",
    command=clear_text,
    bg="lightyellow",
    width=20
).pack()

# output label
Label(
    root,
    text="Hindi Translation"
).pack(pady=10)

# output box
output_text = Text(root, height=8, width=60)
output_text.pack()

root.mainloop()